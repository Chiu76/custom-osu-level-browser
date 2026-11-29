import json
import asyncio

from sqlalchemy import select
from sqlalchemy.orm import Session
from pydantic import TypeAdapter

import aiosu
from aiosu.models import BeatmapUserPlaycount, Score

from orchestrator import TaskStatus, TaskAsync as Task

from src.common.utils import get_beatmap_user_playcounts_dir, get_beatmap_user_scores_dir
from src.common.models.osu_api_data_cache import BeatmapStatus, UserBeatmapScores

from .zzz_common import upsert_items


async def call_api_get_beatmap_user_playcounts(
    user_id: int,
    offset: int,
    client_id: int, 
    client_secret: str,
) -> list[BeatmapUserPlaycount]:
    async with aiosu.v2.Client(
        client_id=client_id,
        client_secret=client_secret,
    ) as client:
        print(f'calling osu!api: get_user_most_played: {user_id=}')
        await asyncio.sleep(1.5)
        return await client.get_user_most_played(
            user_id=user_id,
            limit=100,
            offset=offset
        )


async def get_beatmap_user_playcounts(
    user_id: int, 
    client_id: int, 
    client_secret: str,
):
    keep_calling_api = True
    offset = 0
    current_beatmap_user_playcounts = []

    while keep_calling_api:
        beatmap_user_playcounts = await call_api_get_beatmap_user_playcounts(
            user_id=user_id,
            offset=offset,
            client_id=client_id,
            client_secret=client_secret,
        )

        if not beatmap_user_playcounts:
            keep_calling_api = False

        current_beatmap_user_playcounts += [ 
            {'count': beatmap_user_playcount.count, 'beatmap_id': beatmap_user_playcount.beatmap_id } 
            for beatmap_user_playcount in beatmap_user_playcounts 
        ]

        offset += 100

    return current_beatmap_user_playcounts


async def get_beatmap_user_playcounts_local_storage_cache(
    user_id: int, 
    client_id: int, 
    client_secret: str,
    force_refresh: bool = False,
) -> dict:    
    playcounts_file = get_beatmap_user_playcounts_dir() / f'playcounts_{user_id}.json'
    
    beatmap_user_playcounts = await get_beatmap_user_playcounts(
        user_id=user_id,
        client_id=client_id,
        client_secret=client_secret,
    )

    playcounts_file.write_text(
        json.dumps(beatmap_user_playcounts, indent=4),
        encoding='utf-8',
    )

    return json.loads(playcounts_file.read_text(encoding='utf-8'))


def get_beatmaps_status_dict(session: Session):
    beatmap_id_status = session.execute(
        select(BeatmapStatus.beatmap_id, BeatmapStatus.status)
    ).all()

    return { id: status for id, status in beatmap_id_status }


def get_stored_beatmap_user_playcounts_dict(user_id: int, session: Session):
    beatmap_id_playcount = session.execute(
        select(UserBeatmapScores.beatmap_id, UserBeatmapScores.playcount)
        .where(UserBeatmapScores.user_id == user_id)
    ).all()

    return { id: playcount for id, playcount in beatmap_id_playcount }


async def get_beatmap_ids_to_fetch_scores(
    user_id: int,
    session: Session,
    client_id: int,
    client_secret: str,
    force_refresh: bool,
) -> dict[int, int]:    
    beatmap_user_playcounts = await get_beatmap_user_playcounts_local_storage_cache(
        user_id=user_id,
        client_id=client_id,
        client_secret=client_secret,
        force_refresh=force_refresh,
    )
    stored_beatmap_user_playcounts = get_stored_beatmap_user_playcounts_dict(user_id, session)
    beatmaps_status_dict = get_beatmaps_status_dict(session)
    
    beatmap_ids_to_fetch_scores = {}

    for beatmap_user_playcount in beatmap_user_playcounts:
        beatmap_id = beatmap_user_playcount['beatmap_id']
        beatmap_status = beatmaps_status_dict.get(beatmap_id)

        playcount = beatmap_user_playcount['count']
        stored_playcount = stored_beatmap_user_playcounts.get(beatmap_id)
        
        if (beatmap_status is not None 
            and beatmap_status >= 1
            and playcount != stored_playcount
        ):
            beatmap_ids_to_fetch_scores[beatmap_id] = playcount

    return beatmap_ids_to_fetch_scores


async def call_api_get_user_beatmap_scores(
    user_id: int, 
    beatmap_id: int, 
    client_id: int, 
    client_secret: str
) -> list[Score]:
    async with aiosu.v2.Client(
        client_id=client_id,
        client_secret=client_secret,
    ) as client:
        print(f'calling osu!api: get_user_beatmap_scores: {user_id=}, {beatmap_id=}')
        await asyncio.sleep(1.5)
        return await client.get_user_beatmap_scores(
            user_id=user_id,
            beatmap_id=beatmap_id,
            legacy_only=1,
        )


async def get_user_beatmap_scores_local_storage_cache(
    user_id: int,
    beatmap_id: int,
    client_id: int, 
    client_secret: str, 
    force_refresh: bool = False
) -> list[Score]:
    beatmap_scores_dir = get_beatmap_user_scores_dir(user_id)
    scores_file = beatmap_scores_dir / f'{beatmap_id}.json'

    if not scores_file.exists() or force_refresh:
        scores = await call_api_get_user_beatmap_scores(
            user_id=user_id, 
            beatmap_id=beatmap_id, 
            client_id=client_id, 
            client_secret=client_secret,
        )

        scores_file.write_text(
            TypeAdapter(list[Score]).dump_json(scores, indent=4).decode(),
            encoding='utf-8',
        )

        return scores

    scores = json.loads(scores_file.read_text(encoding='utf-8'))

    return [Score.model_validate(score) for score in scores]


log_messages = {
    'start_task': 'TASK_START: start_task',
    'end_task': 'TASK_END: end_task',
}
    
async def fn(self: Task, user_id: int, session: Session, client_id: int, client_secret: str, force_refresh: bool = False):
    self.log_info('start_task')

    self.vars = {
        'to_import_items': None,
        'did_import_items': None,
        'num_items_to_import': None,
        'num_items_did_import': None,
        'force_refresh': None,
    }

    beatmap_ids_to_fetch_scores = await get_beatmap_ids_to_fetch_scores(
        user_id=user_id,
        session=session, 
        client_id=client_id, 
        client_secret=client_secret, 
        force_refresh=force_refresh, 
    )

    self.vars['force_refresh'] = force_refresh
    
    print(len(beatmap_ids_to_fetch_scores))

    row_contents = []
    for beatmap_id in beatmap_ids_to_fetch_scores:
        try:
            user_beatmap_scores = await get_user_beatmap_scores_local_storage_cache(
                user_id=user_id,
                beatmap_id=beatmap_id,
                client_id=client_id, 
                client_secret=client_secret, 
                ## todo: make it so force_refresh is not required for previously imported scores to be refreshed
                force_refresh=True,
            )
            
            print(user_id, beatmap_id, f'{len(user_beatmap_scores)=}')

            row_contents.append({
                'beatmap_id': beatmap_id,
                'user_id': user_id,
                'playcount': beatmap_ids_to_fetch_scores[beatmap_id],
                'content': TypeAdapter(list[Score]).dump_json(user_beatmap_scores).decode(),
            })
            
        except Exception as e:
            ## todo: better handling of exception of this point of the pipeline, and generalize to apply to other ingestions
            print(user_id, beatmap_id, e)

    self.vars['to_import_items'] = len(row_contents) > 0

    if self.vars['to_import_items'] or self.vars['force_refresh']:
        upsert_items(
            self=self,
            row_contents=row_contents,
            target_table=UserBeatmapScores,
            table_unique_keys=['user_id', 'beatmap_id'],
            session=session,
        )

    if not self.vars['to_import_items']:
        self.status = TaskStatus.SKIPPED
    elif self.vars['did_import_items']:
        self.status = TaskStatus.SUCCESS
    else:
        self.status = TaskStatus.FAILED

    self.log_info('end_task')


def init_task__ingest_user_beatmap_scores(user_id: int, session: Session, client_id: int, client_secret: str, force_refresh: bool = False):
    return Task(
        'task__ingest_user_beatmap_scores',
        fn,
        log_messages,
        user_id,
        session,
        client_id,
        client_secret,
        force_refresh=force_refresh,
    )

import os
from dotenv import load_dotenv

import asyncio

from sqlalchemy.orm import Session

from src.common.db import SessionMaker

from orchestrator import Job

from ..tasks.ad_populate_beatmapsets_api import init_task__populate_beatmapsets_api
from ..tasks.ae_populate_beatmaps_api import init_task__populate_beatmaps_api
from ..tasks.aia_populate_packs_api import init_task__populate_packs_api
from ..tasks.aib_populate_pack_items_api import init_task__populate_pack_items_api
from ..tasks.ah_populate_star_ratings_api import init_task__populate_beatmap_star_ratings_api
from ..tasks.ag_populate_scores_api import init_task__populate_scores_api


load_dotenv()

USER_ID = os.environ['USER_ID']


def run_job__api_import(user_id: int, session: Session):
    job = Job('job__api_import')
    job.to_execute = [
        # init_task__populate_beatmapsets_api(session=session, force_refresh=False),
        # init_task__populate_beatmaps_api(session=session, force_refresh=False),
        # init_task__populate_packs_api(session=session, force_refresh=False),
        # init_task__populate_pack_items_api(session=session, force_refresh=False),
        # init_task__populate_beatmap_star_ratings_api(session=session, force_refresh=False),
        init_task__populate_scores_api(user_id=user_id, session=session, force_refresh=False),
    ]
    job.run()


if __name__ == '__main__':
    with SessionMaker() as session:
        run_job__api_import(USER_ID, session)

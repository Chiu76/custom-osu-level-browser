import os
from dotenv import load_dotenv

import asyncio

from sqlalchemy.orm import Session

from src.common.db import osu_api_data_cache_sessionmaker

from orchestrator import JobAsync

from ..tasks.ingest_user_beatmap_scores import init_task__ingest_user_beatmap_scores


load_dotenv()

USER_ID = os.environ['USER_ID']
CLIENT_ID = os.environ['CLIENT_ID']
CLIENT_SECRET = os.environ['CLIENT_SECRET']


async def run_job__oadc_update(user_id: int, client_id: int, client_secret: str, session: Session):
    job = JobAsync('job__oadc_update')
    job.to_execute = [
        init_task__ingest_user_beatmap_scores(
            user_id=user_id, 
            session=session, 
            client_id=client_id,
            client_secret=client_secret, 
            force_refresh=False,
        ),
    ]
    await job.run()


if __name__ == '__main__':
    with osu_api_data_cache_sessionmaker() as session:
        asyncio.run(run_job__oadc_update(USER_ID, CLIENT_ID, CLIENT_SECRET, session))

import os
from dotenv import load_dotenv

import asyncio

from sqlalchemy.orm import Session

import aiosu

from common.db import oadc_SessionMaker

from orchestrator import JobAsync

from ..tasks.oadc_ingest_user_beatmap_scores import init_task__oadc_ingest_user_beatmap_scores


load_dotenv()

USER_ID = os.environ['USER_ID']
CLIENT_ID = os.environ['CLIENT_ID']
CLIENT_SECRET = os.environ['CLIENT_SECRET']


async def run_job__oadc_update(user_id: int, client_id: int, client_secret: str, session: Session):
    async with aiosu.v2.Client(
        client_id=client_id, 
        client_secret=client_secret,
    ) as client:
        job = JobAsync('job__oadc_update')
        job.to_execute = [
            init_task__oadc_ingest_user_beatmap_scores(user_id=user_id, session=session, client=client, force_refresh=False),
        ]
        await job.run()


async def main():
    with oadc_SessionMaker() as session:
        asyncio.run(run_job__oadc_update(USER_ID, CLIENT_ID, CLIENT_SECRET, session))


if __name__ == '__main__':
    main()

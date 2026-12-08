import asyncio
from fastapi import APIRouter

from common.db import AsyncSessionMaker
from .repositories import BeatmapQueryRepository

from .schemas.requests import BeatmapQueryRequest, BeatmapQueryResponse, BeatmapQueryCountResponse


router = APIRouter()

tasks: set[asyncio.Task] = set()


@router.post('/api/beatmap_query')
async def query(request: BeatmapQueryRequest) -> BeatmapQueryResponse | None:
    try:
        async with AsyncSessionMaker() as session:
            task = asyncio.create_task(BeatmapQueryRepository.query(request, session))
            
            if len(tasks) > 0:
                for t in tasks: t.cancel()
                tasks.clear()
            
            tasks.add(task)

            rows, count = await task
    except asyncio.CancelledError:
        if task.cancelled():
            return None
        raise
    finally:
        tasks.discard(task)

    return BeatmapQueryResponse(
        rows=rows,
        count=count,
    )


@router.post('/api/beatmap_query_count')
async def count(request: BeatmapQueryRequest) -> BeatmapQueryCountResponse:
    async with AsyncSessionMaker() as session:
        count = await BeatmapQueryRepository.count(request, session)
    
    return BeatmapQueryCountResponse(count=count)

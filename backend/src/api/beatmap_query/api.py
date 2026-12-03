from fastapi import APIRouter

from common.db import AsyncSessionMaker
from .repositories import BeatmapQueryRepository

from .schemas.requests import BeatmapQueryRequest, BeatmapQueryResponse, BeatmapQueryCountResponse


router = APIRouter()

# import asyncio
# tasks: set[asyncio.Task] = set()
# async def task_cancellation_test(request):
#     try:
#         async with AsyncSessionMaker() as session:
#             query_task = asyncio.create_task(BeatmapQueryRepository.query(request, session))
            
#             if len(tasks) > 0:
#                 for task in tasks: task.cancel()
#                 tasks.clear()
            
#             tasks.add(query_task)

#             rows = await query_task
#             count = len(rows)
        
#         return BeatmapQueryResponse(
#             rows=rows,
#             count=count,
#         )
#     except asyncio.CancelledError:
#         return None
    


@router.post('/api/beatmap_query')
async def query(request: BeatmapQueryRequest) -> BeatmapQueryResponse | None:
    async with AsyncSessionMaker() as session:
        rows = await BeatmapQueryRepository.query(request, session)
        if len(rows) < request.limit:
            count = len(rows)
        else:
            count = await BeatmapQueryRepository.count(request, session)
    
    return BeatmapQueryResponse(
        rows=rows,
        count=count,
    )


@router.post('/api/beatmap_query_count')
async def count(request: BeatmapQueryRequest) -> BeatmapQueryCountResponse:
    async with AsyncSessionMaker() as session:
        count = await BeatmapQueryRepository.count(request, session)
    
    return BeatmapQueryCountResponse(
        count=count,
    )

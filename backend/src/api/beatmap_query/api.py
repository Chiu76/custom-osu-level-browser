from fastapi import APIRouter

from common.db import SessionMaker
from .repositories import BeatmapQueryRepository

from .schemas.requests import BeatmapQueryRequest, BeatmapQueryResponse, BeatmapQueryCountResponse


router = APIRouter()


@router.post('/api/beatmap_query')
async def query(request: BeatmapQueryRequest) -> BeatmapQueryResponse:
    with SessionMaker() as session:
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
    with SessionMaker() as session:
        count = await BeatmapQueryRepository.count(request, session)
    
    return BeatmapQueryCountResponse(
        count=count,
    )

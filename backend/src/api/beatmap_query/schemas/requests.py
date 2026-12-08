from typing import Literal
from pydantic import BaseModel

from .specs import CoreSpecs, PresentationSpecs


class BeatmapQueryRequest(BaseModel):
    core_specs: CoreSpecs
    presentation_specs: PresentationSpecs
    limit: int = 2500
    offset: int = 0


class BeatmapQueryRow(BaseModel):
    beatmap_db_id: int
    beatmap_id: int
    beatmapset_id: int
    md5_hash: str
    mode: int
    bpm: float
    difficulty_name: str
    ranked_status: int
    num_hitcircles: int
    num_sliders: int
    num_spinners: int
    approach_rate: float
    overall_difficulty: float
    circle_size: float
    hp_drain: float
    drain_time: int
    total_time: int

    creator_id: int | None

    
    artist: str
    title: str
    owner: str
    song_source: str
    song_tags: str

    owner_id: int | None
    ranked_date: int | None
    ranked_year: int | None
    ranked_month: int | None

    
    grade: str | None
    accuracy: float | None

    
    star_rating: float | None
    star_rating_aim: float | None
    star_rating_speed: float | None
    star_rating_reading: float | None


class BeatmapQueryResponse(BaseModel):
    rows: list[BeatmapQueryRow]
    count: int


class BeatmapQueryCountResponse(BaseModel):
    count: int

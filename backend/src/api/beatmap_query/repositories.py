import asyncio

from sqlalchemy import Select, select, func
from sqlalchemy.ext.asyncio import AsyncSession

from common.models.beatmaps import Beatmap, Beatmapset

from .schemas.requests import BeatmapQueryRequest, BeatmapQueryRow
from .schemas.specs import CoreSpecs, PresentationSpecs

import api.beatmap_query.zzz_core as zzz_core
import api.beatmap_query.zzz_presentation as zzz_presentation


class BeatmapQueryRepository:
    @classmethod
    async def query(cls, request: BeatmapQueryRequest, session: AsyncSession) -> tuple[list[BeatmapQueryRow], int]:
        beatmap_query_stmt = cls.get_beatmap_query_stmt(request.core_specs, request.presentation_specs)

        results = (
            await session.execute(
                beatmap_query_stmt
                    .limit(request.limit)
                    .offset(request.offset)
            )
        ).mappings().all()

        if len(results) < request.limit:
            count = len(results)
        else:
            count = await session.scalar(
                select(func.count())
                .select_from(beatmap_query_stmt.subquery())
            )

        return [BeatmapQueryRow.model_validate(dict(result)) for result in results], count
            
    
    @classmethod
    async def count(cls, request: BeatmapQueryRequest, session: AsyncSession) -> list[BeatmapQueryRow]:
        beatmap_query_stmt = cls.get_beatmap_query_stmt(request.core_specs, request.presentation_specs)

        count = await session.scalar(select(func.count()).select_from(beatmap_query_stmt.subquery()))

        return count


    @classmethod
    def get_beatmap_query_stmt(cls, core_specs: CoreSpecs, presentation_specs: PresentationSpecs) -> Select:
        initial_stmt = cls.get_initial_stmt()
        core_stmt = zzz_core.apply_core_specs(initial_stmt, core_specs)
        beatmap_query_stmt = zzz_presentation.apply_presentation_specs(core_stmt, presentation_specs)

        return beatmap_query_stmt


    @staticmethod
    def get_initial_stmt() -> Select:
        stmt = (
            select(
                Beatmap.id.label('beatmap_db_id'),
                Beatmap.beatmap_id,
                Beatmap.beatmapset_id,
                Beatmap.md5_hash,
                Beatmap.mode,
                Beatmap.bpm,
                Beatmap.difficulty_name,
                Beatmap.ranked_status,
                Beatmap.num_hitcircles,
                Beatmap.num_sliders,
                Beatmap.num_spinners,
                Beatmap.approach_rate,
                Beatmap.overall_difficulty,
                Beatmap.circle_size,
                Beatmap.hp_drain,
                Beatmap.drain_time,
                Beatmap.total_time,

                Beatmap.creator_id,
                Beatmap.creators,
                Beatmap.max_combo,
                Beatmap.play_count,
                Beatmap.pass_count,
                Beatmap.lazer_only,


                Beatmapset.artist,
                Beatmapset.title,
                Beatmapset.owner,
                Beatmapset.song_source,
                Beatmapset.song_tags,

                Beatmapset.owner_id,
                Beatmapset.play_count,
                Beatmapset.favourite_count,
                Beatmapset.rating,
                Beatmapset.genre_id,
                Beatmapset.language_id,
                Beatmapset.spotlight,
                Beatmapset.submitted_date,
                Beatmapset.ranked_date,
                Beatmapset.ranked_year,
                Beatmapset.ranked_month,
            )
            .select_from(Beatmap)
            .join(Beatmapset, Beatmapset.beatmapset_id == Beatmap.beatmapset_id)
        )

        return stmt

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.common.db import ModelOADC


class BeatmapStatus(ModelOADC):
    __tablename__ = 'beatmaps_status'

    beatmap_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    ruleset_id: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[int] = mapped_column(Integer, nullable=False)


class UserBeatmapScores(ModelOADC):
    __tablename__ = 'user_beatmap_scores'

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    beatmap_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    playcount: Mapped[int] = mapped_column(Integer, nullable=False)
    content: Mapped[String] = mapped_column(String, nullable=False)

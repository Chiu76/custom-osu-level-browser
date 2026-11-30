from ..db import Model, engine

from .state import State
from .beatmaps import Beatmapset, Beatmap, BeatmapStarRating
from .collections import Collection, CollectionItem, Pack, PackItem
from .scores import Score


Model.metadata.create_all(engine)

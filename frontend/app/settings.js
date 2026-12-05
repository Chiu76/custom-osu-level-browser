import { createSignal } from "../reactive.js";

import { BeatmapSearchFilterHandler } from "../components/BeatmapSearchFilterHandler.js";
import { BeatmapSortHandler } from "../components/BeatmapSortHandler.js";
import { SearchHandler } from "../components/SearchHandler.js";
import { GroupingTypeHandler } from "../components/GroupingTypeHandler.js";
import { ScoreTopByHandler } from "../components/ScoreTopByHandler.js";
import { CheckboxHandler } from "../components/CheckboxHandler.js";
import { ShowBeatmapsHandler } from "../components/ShowBeatmapsHandler.js";
import { ModFilterHandler } from "../components/ModFilterHandler.js";
import { StarRatingModsHandler } from "../components/StarRatingModsHandler.js";


const [beatmapSearch, setBeatmapSearch, beatmapFilter, setBeatmapFilter] = BeatmapSearchFilterHandler().init();
const [beatmapSort, setBeatmapSort] = BeatmapSortHandler().init();

const [groupingSearch, setGroupingSearch] = SearchHandler("grouping-search").init("");

const [sourceSpecs, setSourceSpecs] = createSignal([{ type: "none" }]);
const [groupingSpecs, setGroupingSpecs] = createSignal([{ type: "none" }]);

const [groupingType, setGroupingType] = GroupingTypeHandler().init();

const [selectedBeatmapSetId, setSelectedBeatmapSetId] = createSignal();
const [selectedBeatmapId, setSelectedBeatmapId] = createSignal();

const [selectedSources, setSelectedSources] = createSignal([]);
const [selectedGroupings, setSelectedGroupings] = createSignal([]);

const [scoreSortBy, setScoreSortBy] = ScoreTopByHandler("score-sort-by").init();
const [attachedScoreTopBy, setAttachedScoreTopBy] = ScoreTopByHandler("attached-score-top-by").init();
const [showBeatmaps, setShowBeatmaps] = ShowBeatmapsHandler().init();

const [modsExactFilter, modsIncludeFilter, modsExcludeFilter] = ModFilterHandler().init();

const [disableBeatmapSets, setDisableBeatmapSets] = CheckboxHandler("disable-beatmap-sets").init(true);

const [starRatingMods, setStarRatingMods] = StarRatingModsHandler().init();

const [showSelectedCounts, setShowSelectedCounts] = CheckboxHandler("show-selected-counts").init();

const [limit, setLimit] = SearchHandler('limit-shown-beatmaps', 'int').init(2500, 0);

export { 
    beatmapSearch, setBeatmapSearch,
    beatmapFilter, setBeatmapFilter, 
    beatmapSort, setBeatmapSort, 
    
    selectedBeatmapSetId, setSelectedBeatmapSetId, 
    selectedBeatmapId, setSelectedBeatmapId,

    groupingSearch, setGroupingSearch,
    groupingType, setGroupingType,
    
    sourceSpecs, setSourceSpecs,
    groupingSpecs, setGroupingSpecs,

    selectedSources, setSelectedSources,
    selectedGroupings, setSelectedGroupings,

    scoreSortBy, setScoreSortBy,
    attachedScoreTopBy, setAttachedScoreTopBy,
    showBeatmaps, setShowBeatmaps,

    modsExactFilter, modsIncludeFilter, modsExcludeFilter,

    disableBeatmapSets, setDisableBeatmapSets,
    starRatingMods, setStarRatingMods,
    showSelectedCounts, setShowSelectedCounts,

    limit, setLimit,
};
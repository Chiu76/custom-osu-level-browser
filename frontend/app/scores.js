import { createSignal, createEffect, createMemo } from "../reactive.js";
import { ScoreContainerHandler } from "../components/ScoreContainerHandler.js";
import { ScoreContentHandler } from "../components/ScoreContentHandler.js";
import { RowScore } from "../components/RowScore.js";

import { 
    scoreSortBy,
    modsExactFilter,	
    modsIncludeFilter,
    modsExcludeFilter,
    selectedBeatmapId,
} from "../app/settings.js";


function buildRequest(top_by, mods_exact, mods_include, mods_exclude, beatmap_db_id) {
    return {
        score_sq_spec: {
            top_by: top_by,
            top_score_only: false,
            mods_exact: mods_exact,
            mods_include: mods_include,
            mods_exclude: mods_exclude,
        },
        beatmap_db_id: beatmap_db_id,
    }
}

function getBeatmapDbId(beatmapId) {
    if (!beatmapId) return;
    const beatmapRows = document.getElementsByClassName("row beatmap");
    const beatmapRow = Array.from(beatmapRows).find((row) => JSON.parse(row.id).beatmap_id === beatmapId);
    return JSON.parse(beatmapRow.id).beatmap_db_id;
}

const [request, setRequest] = createSignal();
let prevRequest = {};

createEffect(() => {
    const top_by = scoreSortBy();
    const mods_exact = modsExactFilter();
    const mods_include = modsIncludeFilter();
    const mods_exclude = modsExcludeFilter();
    const beatmap_db_id = getBeatmapDbId(selectedBeatmapId());
    
    const newRequest = buildRequest(top_by, mods_exact, mods_include, mods_exclude, beatmap_db_id);

    if (JSON.stringify(prevRequest) !== JSON.stringify(newRequest)) {
        console.log("scores: newRequest:", newRequest);
        prevRequest = structuredClone(newRequest);
        setRequest(newRequest);
    }
});

const scoreContentHandler = ScoreContentHandler();
const [scoreQueryRows, setScoreQueryRows] = createSignal([]);

let latestId = 0;
createEffect(() => {
    const req = request();
    const id = ++latestId;
    if (selectedBeatmapId()) {
        scoreContentHandler.queryScores(req)
            .then(response => { 
                if (id === latestId) setScoreQueryRows(response.rows);
            });
    }
    else {
        setScoreQueryRows([]);
    }
});

const scoreContainerHandler = ScoreContainerHandler();
const scoreContainer = scoreContainerHandler.init();

createEffect(() => {
    const rows = scoreQueryRows();
    scoreContainer.replaceChildren();
    if (rows.length > 0) {
        for (let row of rows) {
            scoreContainer.appendChild(RowScore(row))
        }
    }
});

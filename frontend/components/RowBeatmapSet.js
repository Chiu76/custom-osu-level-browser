import { createElementClassContent, monthIntFormatter } from "../utils.js";
import { selectedBeatmapSetId } from "../app/settings.js";

function owner(beatmapSet) {
    return `Owner: ${beatmapSet.owner} / Owner ID: ${beatmapSet.owner_id ?? ""}`
}

function beatmapsetId(beatmapSet) {
    return `Set ID: ${beatmapSet.beatmapset_id}`;
}

function RowBeatmapSet(beatmaps) {
    // first beatmap in set used to access set-related values
    const beatmapSet = beatmaps[0];
    
    const li = createElementClassContent("li", "row beatmap-set");
    
    li.id = JSON.stringify({
        beatmapset_id: beatmapSet.beatmapset_id,
    });
    
    li.appendChild(createElementClassContent("div", "set-marker", "SET"));
    li.appendChild(createElementClassContent("div", "title", beatmapSet.title || "(none)"));
    li.appendChild(createElementClassContent("div", "artist", beatmapSet.artist || "(none)"));
    li.appendChild(createElementClassContent("div", "bpm", `bpm: ${beatmapSet.bpm}`));
    li.appendChild(createElementClassContent("div", "ranked-year-month", `${beatmapSet.ranked_year} / ${monthIntFormatter(beatmapSet.ranked_month)}`));
    li.appendChild(createElementClassContent("div", "beatmap-set-id", beatmapsetId(beatmapSet)));
    li.appendChild(createElementClassContent("div", "owner", owner(beatmapSet)));
    
    if (beatmapSet.beatmapset_id == selectedBeatmapSetId()) {
        li.classList.add("highlighted");
        li.classList.add("inner-outline-brown");
    }

    return li;
}

export { RowBeatmapSet };
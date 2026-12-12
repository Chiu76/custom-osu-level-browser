import { createElementClassContent, getGradeElement, monthIntFormatter } from "../utils.js";
import { selectedBeatmapSetId, selectedBeatmapId, disableBeatmapSets } from "../app/settings.js";


function accuracy(beatmap) {
    if (beatmap.accuracy) return `${beatmap.accuracy}%`;
    else return "";
}

function beatmapsetId(beatmap) {
    if (beatmap.beatmapset_id) return `Set ID: ${beatmap.beatmapset_id}`
    else return ""
}

function beatmapId(beatmap) {
    if (beatmap.beatmap_id) return `Beatmap ID: ${beatmap.beatmap_id}`
    else return ""
}

function creatorId(beatmap) {
    if (beatmap.creator_id) return `Creator ID: ${beatmap.creator_id}`
    else return ""
}

function ownerId(beatmap) {
    if (beatmap.owner_id) return `Owner ID: ${beatmap.owner_id}`
    else return ""
}

function RowBeatmap(beatmap) {
    const li = createElementClassContent("li", "row beatmap");

    li.id = JSON.stringify({ 
        beatmap_id: beatmap.beatmap_id, 
        beatmapset_id: beatmap.beatmapset_id, 
        beatmap_db_id: beatmap.beatmap_db_id,
    });
    
    li.appendChild(getGradeElement(beatmap.grade ?? ""));
    li.appendChild(createElementClassContent("div", "accuracy", accuracy(beatmap)));
    li.appendChild(createElementClassContent("div", "title", beatmap.title || "(none)"));
    li.appendChild(createElementClassContent("div", "artist", beatmap.artist || "(none)"));
    li.appendChild(createElementClassContent("div", "difficulty-name", `[${beatmap.difficulty_name}]`));
    li.appendChild(createElementClassContent("div", "star-rating", `sr: ${beatmap.star_rating}*`));
    li.appendChild(createElementClassContent("div", "star-rating-aim", `aim:&nbsp;&nbsp;${beatmap.star_rating_aim}*`));
    li.appendChild(createElementClassContent("div", "star-rating-tapping", `tap:&nbsp;&nbsp;&nbsp;${beatmap.star_rating_speed}*`));
    li.appendChild(createElementClassContent("div", "star-rating-reading", `read:&nbsp;${beatmap.star_rating_reading}*`));
    li.appendChild(createElementClassContent("div", "bpm", `bpm: ${beatmap.bpm}`));
    li.appendChild(createElementClassContent("div", "drain-time", `length: ${beatmap.drain_time}s`));
    li.appendChild(createElementClassContent("div", "ranked-year-month", `${beatmap.ranked_year} / ${monthIntFormatter(beatmap.ranked_month)}`));
    li.appendChild(createElementClassContent("div", "beatmap-set-id", `${beatmapId(beatmap)} / ${beatmapsetId(beatmap)}`));
    li.appendChild(createElementClassContent("div", "creator-owner-id", `${creatorId(beatmap)} / ${ownerId(beatmap)}`));

    if (beatmap.beatmapset_id == selectedBeatmapSetId()) {
        li.classList.add("highlighted");        
    }

    if (beatmap.beatmap_id == selectedBeatmapId()) {
        li.classList.add("highlighted");
        li.classList.add("inner-outline-red");
    }
    
    return li;
}

export { RowBeatmap };
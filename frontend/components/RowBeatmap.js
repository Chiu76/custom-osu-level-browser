import { createElementClassContent, getGradeElement } from "../utils.js";
import { selectedBeatmapSetId, selectedBeatmapId, disableBeatmapSets } from "../app/settings.js";


function accuracy(beatmap) {
    if (beatmap.accuracy) return `${beatmap.accuracy}%`;
    else return "";
}

function starRating(beatmap) {
    let starRatingString = "";
    if (beatmap.star_rating) {
        starRatingString = starRatingString.concat(`${beatmap.star_rating}* `);
    }
    if (beatmap.star_rating_aim) {
        starRatingString = starRatingString.concat(`${beatmap.star_rating_aim}* `);
    } 
    if (beatmap.star_rating_speed) {
        starRatingString = starRatingString.concat(`${beatmap.star_rating_speed}* `);
    } 
    if (beatmap.star_rating_reading) {
        starRatingString = starRatingString.concat(`${beatmap.star_rating_reading}* `);
    }   
    return starRatingString;
}

function beatmapsetId(beatmap) {
    if (beatmap.beatmapset_id) return `Beatmap Set ID: ${beatmap.beatmapset_id}`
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
    li.appendChild(createElementClassContent("div", "title", beatmap.title || "(empty title)"));
    li.appendChild(createElementClassContent("div", "artist", beatmap.artist || "(empty artist)"));
    li.appendChild(createElementClassContent("div", "difficulty-name", `[${beatmap.difficulty_name}]`));
    li.appendChild(createElementClassContent("div", "star-rating", starRating(beatmap)));
    li.appendChild(createElementClassContent("div", "bpm", `${beatmap.bpm} BPM`));
    li.appendChild(createElementClassContent("div", "beatmap-set-id", beatmapsetId(beatmap)));
    li.appendChild(createElementClassContent("div", "beatmap-id", beatmapId(beatmap)));
    li.appendChild(createElementClassContent("div", "owner-id", ownerId(beatmap)));
    li.appendChild(createElementClassContent("div", "creator-id", creatorId(beatmap)));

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
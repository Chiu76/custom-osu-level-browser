import { 
    selectedBeatmapSetId, setSelectedBeatmapSetId, 
    selectedBeatmapId, setSelectedBeatmapId, 
    // beatmapFilter, setBeatmapFilter,
} from "../app/settings.js";

export function BeatmapContainerHandler() {
    function onClickBeatmapRow(event) {
        if (event.target.classList.contains("beatmap-set-id") || event.target.classList.contains("creator-owner-id")) {
            return;
        }

        const row = event.target.closest(".row");

        if (row.classList.contains("beatmap-set")) {
            const rowId = JSON.parse(row.id);
            const beatmapsetId = rowId.beatmapset_id;

            if (beatmapsetId != selectedBeatmapSetId()) {
                setSelectedBeatmapSetId(beatmapsetId);
                setSelectedBeatmapId(undefined);
            }
            else {
                setSelectedBeatmapSetId(undefined);
                setSelectedBeatmapId(undefined);
            }
        }

        else if (row.classList.contains("beatmap")) {
            const rowId = JSON.parse(row.id);
            const beatmapId = rowId.beatmap_id;
            const beatmapsetId = rowId.beatmapset_id;

            if (beatmapId !== selectedBeatmapId()) {
                setSelectedBeatmapId(beatmapId);
                if (beatmapsetId !== selectedBeatmapSetId()) setSelectedBeatmapSetId(beatmapsetId);
            }
            else {
                setSelectedBeatmapId(undefined);
                setSelectedBeatmapSetId(undefined);
            }
        }
    }

    // function onRightClickBeatmapRow(event) {
    //     const inputElement = document.getElementById("beatmap-search-filter").getElementsByTagName("input")[0];
    //     if (event.target.classList[0] === "bpm") {
    //         const value = parseFloat(event.target.innerText.split(" ")[0]);
    //         const valueLower = (value - 5).toString()
    //         const valueHigher = (value + 5).toString()
    //         const filterValue = "".concat("bpm=", valueLower, "-", valueHigher);
    //         inputElement.value = filterValue;
    //     }
    // }

    function init() {
        const beatmapListContainer = document.getElementById("beatmap-list-container");
        beatmapListContainer.addEventListener("click", (event) => onClickBeatmapRow(event));
        // beatmapListContainer.addEventListener("contextmenu", (event) => { event.preventDefault(); onRightClickBeatmapRow(event) });
        return beatmapListContainer;
    }

    return {
        init,
    }
}
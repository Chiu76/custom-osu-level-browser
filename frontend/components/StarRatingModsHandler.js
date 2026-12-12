import { createSignal } from "../reactive.js";
import { SelectHandler } from "../handlers/SelectHandler.js";

export function StarRatingModsHandler() {
    const [starRatingMods, setStarRatingMods] = createSignal();
    
    const parentElement = document.getElementById("star-rating-mods");
    const selectElement = parentElement.getElementsByTagName("select")[0];

    const modsValues = {
        "NM": ["nm"],
        "HR": ["hr"],
        "DT": ["dt"],
        "DTHR": ["dt", "hr"],
    }

    function onChange(field) {
        setStarRatingMods(modsValues[field]);
    }

    function init() {
        SelectHandler().init(selectElement, onChange, Object.keys(modsValues));

        onChange(selectElement.value);

        return [starRatingMods, setStarRatingMods]
    }

    return {
        init,
    };
}
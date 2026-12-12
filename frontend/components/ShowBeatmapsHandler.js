import { schemas } from "../utils.js";
import { RadioHandler } from "../handlers/RadioHandler.js";

export function ShowBeatmapsHandler() {    
    const showBeatmapsValues = schemas["AttachedScoreSpec"]["properties"]["show_beatmaps"]["enum"];

    function init() {
        const labelValues = {};
        for (const value of showBeatmapsValues) {
            labelValues[value] = value;
        }
        return RadioHandler("show-beatmaps").init(Object.entries(labelValues), "show-beatmaps");
    }

    return {
        init,
    };
}
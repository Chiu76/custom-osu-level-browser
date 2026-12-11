import { createSignal } from "../reactive.js";
import { schemas } from "../utils.js";
import { SelectHandler } from "../handlers/SelectHandler.js";
import { DirHandler } from "../handlers/DirHandler.js";

export function ScoreTopByHandler(parentId) {
    const [attachedScoreTopBy, setAttachedScoreTopBy] = createSignal();
    
    const topByValues = schemas["TopBy"]["properties"]["field"]["enum"];
    
    const parentElement = document.getElementById(parentId);
    const selectElement = parentElement.getElementsByTagName("select")[0];
    const dirElement = parentElement.getElementsByClassName("dir")[0];

    function selectOnChange(field) {
        setAttachedScoreTopBy({
            field: field,
            dir: dirElement.innerText,
        });
    }

    function init() {
        SelectHandler().init(selectElement, selectOnChange, topByValues);
        DirHandler().init(dirElement, selectElement, "desc");

        selectOnChange(selectElement.value);

        return [attachedScoreTopBy, setAttachedScoreTopBy]
    }

    return {
        init,
    };
}
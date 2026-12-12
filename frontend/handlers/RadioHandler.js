import { createSignal } from "../reactive.js";
import { schemas } from "../utils.js";

export function RadioHandler(parentId) {
    const [radio, setRadio] = createSignal();

    const radioParent = document.getElementById(parentId);
    const radioInputs = radioParent.getElementsByTagName("input");

    function init(labelValues, name, onChange) {
        for (const [label, value] of labelValues) {
            const inputElement = document.createElement("input");
            inputElement.type = "radio";
            inputElement.name = name;
            inputElement.value = value;
            inputElement.id = name.concat("-", value);

            const labelElement = document.createElement("label");
            labelElement.htmlFor = name.concat("-", value);
            labelElement.innerText = label;

            inputElement.addEventListener("change", (event) => setRadio(event.target.value));
            
            radioParent.appendChild(inputElement)
            radioParent.appendChild(labelElement)
        }

        radioInputs[0].checked = true;
        radioInputs[0].dispatchEvent(new Event("change"));

        return [radio, setRadio];
    }

    return {
        init,
    }
}
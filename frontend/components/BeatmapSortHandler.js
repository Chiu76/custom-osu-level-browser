import { createSignal } from "../reactive.js";
import { schemas } from "../utils.js";

// todo: refactor to use SelectHandler and DirHandler
export function BeatmapSortHandler() {
    const [sort, setSort] = createSignal([]);
 
    const fieldValues = schemas["Sort"]["properties"]["field"]["anyOf"][0]["enum"].sort();
    
    function updateSortSelect(parentId, value) {
        const sortSelect = document.getElementById(parentId).getElementsByTagName("select")[0];
        sortSelect.value = value;
        sortSelect.dispatchEvent(new Event("change"));
    }

    function updateSortAtIndex(index, field, dir) {
        const sortContent = sort();
        sortContent[index] = { field: field, dir: dir };
        return sortContent;
    }

    function createElementOption(value) {
        const option = document.createElement("option");
        option.value = value;
        option.innerText = value;
        return option;
    }

    function instantiateSortDir(sortSelect, sortDir) {
        sortDir.innerText = "asc";
        sortDir.addEventListener("click", () => { 
            if (sortDir.innerText == "asc") sortDir.innerText = "desc";
            else if (sortDir.innerText == "desc") sortDir.innerText = "asc";
            sortSelect.dispatchEvent(new Event("change"));
        });
    }
    
    function instantiateSortSelect(sortSelect, sortDir, index) {
        for (let fieldValue of fieldValues) {
            sortSelect.appendChild(createElementOption(fieldValue));
        }
        sortSelect.addEventListener("change", (event) => { 
            setSort(
                updateSortAtIndex(index, event.target.value, sortDir.innerText)
            ); 
            sortSelect.style.width = `${event.target.value.length + 2}ch`;
            console.log(sortSelect, sortSelect.style.width, event.target.value.length);
        });        
    }

    function instantiateSort(parentId, index) {
        const sortParent = document.getElementById(parentId);
        const sortSelect = sortParent.getElementsByTagName("select")[0];
        const sortDir = sortParent.getElementsByClassName("dir")[0];

        instantiateSortSelect(sortSelect, sortDir, index);
        instantiateSortDir(sortSelect, sortDir);
    }

    function init() {
        instantiateSort("sort-primary", 0);
        instantiateSort("sort-secondary", 1);
        instantiateSort("sort-third", 2);
        instantiateSort("sort-fourth", 3);

        // default values
        updateSortSelect("sort-primary", "artist");
        updateSortSelect("sort-secondary", "title");
        updateSortSelect("sort-third", "beatmapset_id");
        updateSortSelect("sort-fourth", "star_rating");

        return [sort, setSort];
    }

    return {
        init,
    };
}
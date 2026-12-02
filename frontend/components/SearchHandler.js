import { createSignal } from "../reactive.js";

export function SearchHandler(parentId) {
    const [search, setSearch] = createSignal();

    const searchParent = document.getElementById(parentId);
    const searchInput = searchParent.getElementsByTagName("input")[0];

    function init(initialValue) {
        setSearch(initialValue);
        searchInput.value = initialValue;

        let timeout;
        searchInput.addEventListener("input", (event) => {
            clearTimeout(timeout);
            timeout = setTimeout(() => {
                let value = parseInt(event.target.value);
                if (Number.isNaN(value) || value === "") {
                    value = initialValue;
                    searchInput.value = initialValue;
                }
                setSearch(value);
            }, 250);
        });

        return [search, setSearch];
    }

    return {
        init,
    }
}
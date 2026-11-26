const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#primary-navigation");

if (menuToggle && navigation) {
    menuToggle.addEventListener("click", () => {
        const isExpanded = menuToggle.getAttribute("aria-expanded") === "true";
        menuToggle.setAttribute("aria-expanded", String(!isExpanded));
        navigation.classList.toggle("is-open", !isExpanded);
    });
}

const bagCount = document.querySelector(".bag-count");
const savedCount = Number.parseInt(localStorage.getItem("super-store-bag-count") || "0", 10);
let itemCount = Number.isFinite(savedCount) && savedCount >= 0 ? savedCount : 0;

if (bagCount) {
    bagCount.textContent = String(itemCount);
}

document.querySelectorAll("[data-add-to-bag]").forEach((button) => {
    button.addEventListener("click", () => {
        itemCount += 1;
        localStorage.setItem("super-store-bag-count", String(itemCount));
        if (bagCount) {
            bagCount.textContent = String(itemCount);
        }
        button.innerHTML = "Added to bag <span aria-hidden=\"true\">✓</span>";
    });
});

const searchInput = document.querySelector("[data-product-search]");
const productCards = Array.from(document.querySelectorAll("[data-product-card]"));
const emptySearch = document.querySelector("[data-empty-search]");

if (searchInput) {
    searchInput.addEventListener("input", () => {
        const query = searchInput.value.trim().toLowerCase();
        let visibleCount = 0;

        productCards.forEach((card) => {
            const matches = card.dataset.searchText.toLowerCase().includes(query);
            card.hidden = !matches;
            if (matches) {
                visibleCount += 1;
            }
        });

        if (emptySearch) {
            emptySearch.hidden = visibleCount > 0;
        }
    });
}

const currentYear = document.querySelector("[data-current-year]");
if (currentYear) {
    currentYear.textContent = String(new Date().getFullYear());
}

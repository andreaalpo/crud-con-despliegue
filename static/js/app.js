const filterSelect = document.getElementById("category-filter");
const tableBody = document.getElementById("product-table-body");
const filterResult = document.getElementById("filter-result");

if (filterSelect && tableBody && filterResult) {
  const rows = Array.from(tableBody.querySelectorAll("tr[data-category]"));

  const updateFilter = () => {
    const selectedCategory = filterSelect.value;
    let visibleCount = 0;

    rows.forEach((row) => {
      const matches =
        selectedCategory === "all" || row.dataset.category === selectedCategory;
      row.hidden = !matches;

      if (matches) {
        visibleCount += 1;
      }
    });

    filterResult.textContent = `Mostrando ${visibleCount} producto(s).`;
  };

  filterSelect.addEventListener("change", updateFilter);
  updateFilter();
}

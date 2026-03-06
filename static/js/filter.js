document.addEventListener("DOMContentLoaded", () => {
  const filterInput = document.getElementById("vulnFilter");

  filterInput.addEventListener("input", () => {
    const filterValue = filterInput.value.toLowerCase();
    const cards = document.querySelectorAll(".vuln-card");

    cards.forEach(card => {
      const text = card.innerText.toLowerCase();
      card.style.display = text.includes(filterValue) ? "" : "none";
    });
  });
});

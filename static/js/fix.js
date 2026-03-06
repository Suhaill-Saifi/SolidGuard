document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".fix-button").forEach(button => {
    button.addEventListener("click", async () => {
      const snippet = button.dataset.snippet;
      const vuln = button.dataset.vuln;

      button.textContent = "⏳ Fetching Fix...";
      const res = await fetch("/get_fix", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ snippet, vuln_type: vuln })
      });
      const data = await res.json();
      const resultBox = button.nextElementSibling;
      resultBox.textContent = data.fix;
      button.textContent = "💡 Get Fix Suggestion";
    });
  });
});

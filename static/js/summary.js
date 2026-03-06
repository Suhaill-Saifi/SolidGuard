document.addEventListener("DOMContentLoaded", () => {
            const severityCounter = {{ severity_counter | tojson }};
            const summaryBox = document.querySelector(".summary-container");

            // Add data dynamically if needed (in case you want to show animations or transitions)
            for (const [severity, count] of Object.entries(severityCounter)) {
                const divItem = document.createElement("div");
                divItem.innerHTML = `<strong>${severity.charAt(0).toUpperCase() + severity.slice(1)} Severity:</strong> <span>${count}</span>`;
                summaryBox.appendChild(divItem);
            }
        });

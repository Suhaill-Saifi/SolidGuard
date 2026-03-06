const dropArea = document.getElementById("drop-area");
const fileInput = document.getElementById("file");
const fileNameDisplay = document.getElementById("file-name");

// Highlight drop area
["dragenter", "dragover"].forEach((eventName) => {
  dropArea.addEventListener(eventName, (e) => {
    e.preventDefault();
    dropArea.classList.add("highlight");
  });
});

["dragleave", "drop"].forEach((eventName) => {
  dropArea.addEventListener(eventName, (e) => {
    e.preventDefault();
    dropArea.classList.remove("highlight");
  });
});

// Handle drop file
dropArea.addEventListener("drop", (e) => {
  const files = e.dataTransfer.files;
  if (files.length > 0) {
    fileInput.files = files;
    showFileName(files[0].name);
  }
});

// Show file name on input change
fileInput.addEventListener("change", () => {
  if (fileInput.files.length > 0) {
    showFileName(fileInput.files[0].name);
  }
});

// Optional: clicking drop area opens file dialog
dropArea.addEventListener("click", () => {
  fileInput.click();
});

function showFileName(name) {
  fileNameDisplay.textContent = `Selected file: ${name}`;
}

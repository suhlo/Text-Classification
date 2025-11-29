document.addEventListener("DOMContentLoaded", function () {
  const formText = document.getElementById("text");
  const detectBtn = document.getElementById("detect-btn");
  const clearBtn = document.getElementById("clear-btn");
  const resultDiv = document.getElementById("result");
  const exampleChips = document.querySelectorAll(".chip");

  function setLoading(isLoading) {
    if (isLoading) {
      detectBtn.classList.add("btn-loading");
      detectBtn.disabled = true;
      detectBtn.querySelector(".btn-label").textContent = "Detecting...";
    } else {
      detectBtn.classList.remove("btn-loading");
      detectBtn.disabled = false;
      detectBtn.querySelector(".btn-label").textContent = "Detect language";
    }
  }

  function showPlaceholder() {
    resultDiv.classList.add("empty");
    resultDiv.innerHTML = `
      <div class="result-placeholder">
        <div class="placeholder-icon">🔍</div>
        <p>No prediction yet. Enter some text on the left and click <strong>Detect language</strong>.</p>
      </div>
    `;
  }

  function showError(message) {
    resultDiv.classList.remove("empty");
    resultDiv.innerHTML = `
      <div class="result-error">
        <strong>Error:</strong> ${message}
      </div>
    `;
  }

  function showResult(data) {
    resultDiv.classList.remove("empty");

    const modelLabel = data.predicted_label || "Unknown";
    const correctedLabel = data.corrected_label || modelLabel;
    const detectedCode = data.detected_language_code || "N/A";
    const usedOverride = !!data.used_langdetect_override;

    const overrideClass = usedOverride
      ? "result-override result-override-on"
      : "result-override result-override-off";
    const overrideText = usedOverride ? "Override: used" : "Override: not used";

    resultDiv.innerHTML = `
      <div class="result-content">
        <div class="result-row">
          <div class="result-label">Final label</div>
          <div class="result-value">
            <span class="result-pill">
              <span class="result-pill-dot"></span>
              ${correctedLabel}
            </span>
          </div>
        </div>

        <div class="result-row">
          <div class="result-label">Model label (raw)</div>
          <div class="result-value">
            ${modelLabel}
          </div>
        </div>

        <div class="result-row">
          <div class="result-label">langdetect code</div>
          <div class="result-value">
            <span class="result-code">${detectedCode}</span>
          </div>
        </div>

        <div class="result-row">
          <div class="result-label">Logic</div>
          <div class="result-value">
            <span class="${overrideClass}">
              ${overrideText}
            </span>
          </div>
        </div>
      </div>
    `;
  }

  function sendRequest() {
    const text = formText.value.trim();

    if (!text) {
      showError("Please enter some text first.");
      return;
    }

    setLoading(true);
    resultDiv.classList.remove("empty");

    fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: text }),
    })
      .then((response) => response.json())
      .then((data) => {
        if (data.error) {
          showError(data.error);
        } else {
          showResult(data);
        }
      })
      .catch((error) => {
        console.error(error);
        showError("Request failed or server error.");
      })
      .finally(() => {
        setLoading(false);
      });
  }

  // Detect button click
  detectBtn.addEventListener("click", function () {
    sendRequest();
  });

  // Clear button
  clearBtn.addEventListener("click", function () {
    formText.value = "";
    showPlaceholder();
    formText.focus();
  });

  // Enter + Ctrl/⌘ + Enter shortcuts
  formText.addEventListener("keydown", function (event) {
    if ((event.ctrlKey || event.metaKey) && event.key === "Enter") {
      event.preventDefault();
      sendRequest();
    }
  });

  // Example chips click -> fill text
  exampleChips.forEach((chip) => {
    chip.addEventListener("click", () => {
      const text = chip.getAttribute("data-text") || "";
      formText.value = text;
      formText.focus();
    });
  });

  // Initial state
  showPlaceholder();
});


const form = document.getElementById("startupForm");

const analyzeBtn = document.getElementById("analyzeBtn");
const loading = document.getElementById("loading");
const results = document.getElementById("results");
const errorBox = document.getElementById("errorBox");

const reportContent = document.getElementById("reportContent");
const downloadBtn = document.getElementById("downloadBtn");


form.addEventListener("submit", async function(event) {

    event.preventDefault();

    results.classList.add("hidden");
    errorBox.classList.add("hidden");
    loading.classList.remove("hidden");

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analyzing your startup...";

    const data = {
        startup_idea: document.getElementById("startup_idea").value.trim(),
        industry: document.getElementById("industry").value,
        country: document.getElementById("country").value.trim(),
        target_audience: document.getElementById("target_audience").value.trim(),
        budget: Number(document.getElementById("budget").value),
        currency: document.getElementById("currency").value
    };

    try {

        const response = await fetch("/analyze", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Analysis failed");
        }

        reportContent.textContent = result.report;

        downloadBtn.href = result.download_url;

        loading.classList.add("hidden");
        results.classList.remove("hidden");

        results.scrollIntoView({
            behavior: "smooth"
        });

    } catch(error) {

        loading.classList.add("hidden");

        errorBox.textContent =
            "Error: " + error.message;

        errorBox.classList.remove("hidden");

    } finally {

        analyzeBtn.disabled = false;

        analyzeBtn.innerHTML =
            'Generate Business Strategy <span>→</span>';

    }

});

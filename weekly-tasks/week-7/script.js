// Week 7 — read the Python record, then switch between site and stage.

let reports = [];
let siteIndex = 0;
let stepIndex = 0;

const SITE_NAMES = ["Booking page", "Checkout", "Guidance page"];
const STEP_NAMES = ["Action", "Collection", "Server"];

const siteButtons = document.querySelectorAll("#site-buttons [data-site]");
const stepButtons = document.querySelectorAll("#step-buttons [data-step]");
const title = document.getElementById("step-title");
const meta = document.getElementById("step-meta");
const text = document.getElementById("step-text");
const chart = document.getElementById("step-chart");

function setPressed() {
  for (const button of siteButtons) {
    button.setAttribute("aria-pressed", String(Number(button.dataset.site) === siteIndex));
  }
  for (const button of stepButtons) {
    if (Number(button.dataset.step) === stepIndex) {
      button.setAttribute("aria-current", "step");
    } else {
      button.removeAttribute("aria-current");
    }
  }
}

function showStep() {
  const report = reports[siteIndex];
  if (!report) return;

  const stage = report.stages[stepIndex];
  title.textContent = SITE_NAMES[siteIndex] + " — " + STEP_NAMES[stepIndex];
  meta.textContent =
    report.domain +
    " · visited " + report.visited +
    " · " + report.totals.cookies + " cookies, " +
    report.totals.parties + " parties, " +
    report.totals.fields + " form fields";
  text.textContent = stage.text;

  chart.replaceChildren();
  const template = document.getElementById("site-" + siteIndex + "-step-" + stepIndex);
  if (template) {
    chart.append(template.content.cloneNode(true));
  } else {
    const missing = document.createElement("p");
    missing.className = "note";
    missing.textContent = "No visual evidence was written for this combination yet.";
    chart.append(missing);
  }

  setPressed();
}

async function loadResults() {
  try {
    const response = await fetch("result/journey.json");
    if (!response.ok) throw new Error("HTTP " + response.status);
    reports = await response.json();
    showStep();
  } catch (error) {
    // Opening the file directly: fetch is blocked, so use the copy that
    // make_journey.py also writes as a script.
    if (Array.isArray(window.JOURNEY)) {
      reports = window.JOURNEY;
      showStep();
      console.warn("Used result/journey.js because result/journey.json could not be fetched.", error);
      return;
    }
    text.textContent =
      "Could not load result/journey.json. Run make_journey.py, then open this page through a local server " +
      "(for example python -m http.server) rather than double-clicking it.";
    console.error(error);
  }
}

for (const button of siteButtons) {
  button.addEventListener("click", () => {
    siteIndex = Number(button.dataset.site);
    showStep();
  });
}

for (const button of stepButtons) {
  button.addEventListener("click", () => {
    stepIndex = Number(button.dataset.step);
    showStep();
  });
}

loadResults();

// Week 6 — search, render, and show what the server did to the order.

const form = document.getElementById("search-form");
const status = document.getElementById("status");
const list = document.getElementById("results");
const stage = document.body.dataset.stage;

function readableDate(value) {
  if (!value) return "date missing";
  const stamp = new Date(value);
  if (Number.isNaN(stamp.getTime())) return value;
  return stamp.toLocaleDateString("en-GB", { day: "2-digit", month: "short", year: "numeric" });
}

function item(article) {
  const li = document.createElement("li");

  const meta = document.createElement("div");
  meta.className = "meta";

  const source = document.createElement("span");
  source.textContent = article.source || "unknown source";
  meta.append(source);

  const date = document.createElement("span");
  date.textContent = readableDate(article.published);
  meta.append(date);

  if (typeof article.score === "number" && stage !== "1") {
    const score = document.createElement("span");
    score.className = "score";
    score.textContent = "score " + article.score;
    meta.append(score);
  }

  const heading = document.createElement("h2");
  const link = document.createElement("a");
  link.href = article.url;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  link.textContent = article.title || "untitled";
  heading.append(link);

  const summary = document.createElement("p");
  summary.textContent = article.description || "No description returned with this article.";

  li.append(meta, heading, summary);
  return li;
}

function render(payload) {
  list.replaceChildren();
  status.textContent =
    payload.count === 0
      ? "None of the " + payload.fetched + " returned articles matched the filters."
      : payload.count + " of " + payload.fetched + " returned articles shown.";

  payload.articles.forEach((article) => list.append(item(article)));
}

async function search(event) {
  if (event) event.preventDefault();

  const data = new FormData(form);
  const params = new URLSearchParams();
  params.set("stage", stage);

  for (const [name, value] of data.entries()) {
    if (String(value).trim()) params.set(name, String(value).trim());
  }

  status.textContent = "Searching…";
  list.replaceChildren();

  try {
    const response = await fetch("/api/news?" + params.toString());
    const payload = await response.json();

    if (!response.ok) {
      status.textContent = payload.error || "The request failed.";
      return;
    }
    render(payload);
  } catch (error) {
    status.textContent = "Could not reach the server: " + error.message;
  }
}

form.addEventListener("submit", search);

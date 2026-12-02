// Week 3: every click on the drawing becomes one row.
// Five fields only: part, x, y, time, and the size of the drawing at the moment of the click.
const STORAGE_KEY = "longfan-week3-clicks-v1";

const frame = document.getElementById("frame");
const drawing = document.getElementById("drawing");
const hotspots = Array.from(document.querySelectorAll(".hotspot"));
const rowsBody = document.getElementById("rows");
const counters = {
  sun: document.getElementById("count-sun"),
  face: document.getElementById("count-face"),
  house: document.getElementById("count-house"),
  tree: document.getElementById("count-tree"),
  background: document.getElementById("count-background"),
  total: document.getElementById("count-total"),
};

function readLog() {
  try {
    const parsed = JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]");
    return Array.isArray(parsed) ? parsed.filter(isRow) : [];
  } catch (error) {
    return [];
  }
}

function isRow(item) {
  return item
    && typeof item.part === "string"
    && Number.isFinite(item.x) && Number.isFinite(item.y)
    && typeof item.time === "string";
}

let log = readLog();

function whichPart(event) {
  const box = drawing.getBoundingClientRect();
  for (const spot of hotspots) {
    const rect = spot.getBoundingClientRect();
    if (event.clientX >= rect.left && event.clientX <= rect.right
      && event.clientY >= rect.top && event.clientY <= rect.bottom) {
      return { part: spot.dataset.part, box };
    }
  }
  return { part: "background", box };
}

function recordClick(event) {
  const { part, box } = whichPart(event);
  const x = Number(((event.clientX - box.left) / box.width).toFixed(3));
  const y = Number(((event.clientY - box.top) / box.height).toFixed(3));

  log.push({
    part,
    x,
    y,
    time: new Date().toISOString(),
    image_width: Math.round(box.width),
  });

  localStorage.setItem(STORAGE_KEY, JSON.stringify(log));
  render();
}

function render() {
  const totals = { sun: 0, face: 0, house: 0, tree: 0, background: 0 };
  for (const row of log) {
    if (row.part in totals) totals[row.part] += 1;
  }
  for (const key of Object.keys(totals)) counters[key].textContent = totals[key];
  counters.total.textContent = log.length;

  rowsBody.replaceChildren();
  if (log.length === 0) {
    const row = rowsBody.insertRow();
    const cell = row.insertCell();
    cell.colSpan = 4;
    cell.textContent = "No rows yet.";
    return;
  }

  for (const row of log.slice(-8).reverse()) {
    const tr = rowsBody.insertRow();
    tr.insertCell().textContent = row.part;
    tr.insertCell().textContent = row.x.toFixed(2);
    tr.insertCell().textContent = row.y.toFixed(2);
    tr.insertCell().textContent = row.time.replace("T", " ").slice(0, 19);
  }
}

function download(text, filename, type) {
  const blob = new Blob([text], { type });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function asCsv() {
  const escape = (value) => {
    const text = String(value);
    return /[",\r\n]/.test(text) ? '"' + text.replace(/"/g, '""') + '"' : text;
  };
  const header = ["part", "x", "y", "time", "image_width"].join(",");
  const lines = log.map((row) => [row.part, row.x, row.y, row.time, row.image_width]
    .map(escape).join(","));
  return [header, ...lines].join("\r\n") + "\r\n";
}

frame.addEventListener("click", recordClick);

document.getElementById("save-json").addEventListener("click", () => {
  download(JSON.stringify(log, null, 2), "interaction-log.json", "application/json;charset=utf-8");
});

document.getElementById("save-csv").addEventListener("click", () => {
  download(asCsv(), "interaction-log.csv", "text/csv;charset=utf-8");
});

document.getElementById("clear").addEventListener("click", () => {
  if (!log.length) return;
  if (!confirm(`Delete ${log.length} rows from this browser? Save them first if you still need them.`)) return;
  log = [];
  localStorage.setItem(STORAGE_KEY, "[]");
  render();
});

render();

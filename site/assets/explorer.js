"use strict";

const studies = {
  "erp-core-mmn": {
    title: "ERP CORE · Fz",
    labels: ["Frequent (80 dB)", "Rare (70 dB)", "Rare − frequent"],
    note: "Descriptive contrast from one public recording. The protocol changes both tone level and how often the tone occurs."
  },
  synthetic: {
    title: "Synthetic baseline",
    labels: ["Reference", "Perturbation", "Perturbation − reference"],
    note: "A simulated trace with a known injected response. The baseline tests event alignment and signal recovery."
  }
};
const series = [
  {key: "reference", color: "--blue"},
  {key: "perturbation", color: "--cyan"},
  {key: "difference", color: "--honey"}
];
const views = {difference: [2], conditions: [0, 1], all: [0, 1, 2]};
const cache = new Map();
const mainPlot = document.getElementById("main-plot");
const heroPlot = document.getElementById("hero-plot");
const tabs = [...document.querySelectorAll("[data-study]")];
const mode = document.getElementById("trace-mode");
const cursor = document.getElementById("time-cursor");
const output = document.getElementById("cursor-readout");
const metrics = document.getElementById("study-metrics");

let active = "erp-core-mmn";
let recording;
let preview;
let mainGeometry;

async function readStudy(name) {
  if (cache.has(name)) return cache.get(name);
  const path = "data/" + name + "/";
  const [trace, metadata] = await Promise.all([
    fetch(path + "waveforms.csv"),
    fetch(path + "summary.json")
  ]);
  if (!trace.ok || !metadata.ok) throw new Error("Study files are unavailable");
  const [csv, summary] = await Promise.all([trace.text(), metadata.json()]);
  const samples = csv.trim().split(/\r?\n/).slice(1).map(line => line.split(",").map(Number));
  if (samples.length < 2 || samples.some(row => row.length !== 4 || !row.every(Number.isFinite))) {
    throw new Error("Invalid waveform samples");
  }
  const study = {samples, summary};
  cache.set(name, study);
  return study;
}

function draw(canvas, samples, traceIndices, selectedIndex, compact = false) {
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  if (!width || !height) return;
  const ratio = window.devicePixelRatio || 1;
  canvas.width = Math.round(width * ratio);
  canvas.height = Math.round(height * ratio);
  const ctx = canvas.getContext("2d");
  ctx.scale(ratio, ratio);

  const css = getComputedStyle(document.documentElement);
  const color = name => css.getPropertyValue(name).trim();
  const margins = {left: 54, right: 16, top: 18, bottom: 39};
  const bottom = height - margins.bottom;
  const right = width - margins.right;
  const minTime = samples[0][0];
  const maxTime = samples.at(-1)[0];
  const largest = Math.max(...samples.flatMap(row => traceIndices.map(index => Math.abs(row[index + 1]))));
  const interval = Math.max(1, Math.ceil(largest / 3));
  const limit = interval * 3;
  const x = seconds => margins.left + (seconds - minTime) / (maxTime - minTime) * (right - margins.left);
  const y = value => margins.top + (limit - value) / (2 * limit) * (bottom - margins.top);

  function line(left, top, endX, endY, paint, lineWidth = 1) {
    ctx.strokeStyle = paint;
    ctx.lineWidth = lineWidth;
    ctx.beginPath();
    ctx.moveTo(left, top);
    ctx.lineTo(endX, endY);
    ctx.stroke();
  }

  ctx.font = (compact ? "10px " : "11px ") + color("--mono");
  ctx.fillStyle = color("--muted");
  ctx.textAlign = "right";
  ctx.textBaseline = "middle";
  const yTicks = compact ? [-limit, 0, limit] : [-limit, -2 * interval, -interval, 0, interval, 2 * interval, limit];
  for (const tick of yTicks) {
    line(margins.left, y(tick), right, y(tick), color(tick === 0 ? "--border-strong" : "--grid"));
    ctx.fillText(String(tick), margins.left - 7, y(tick));
  }
  ctx.textAlign = "center";
  ctx.textBaseline = "top";
  const xTicks = width < 400 ? [-200, 0, 200, 400] : [-200, -100, 0, 100, 200, 300, 400, 500];
  for (const tick of xTicks) {
    if (tick / 1000 < minTime || tick / 1000 > maxTime) continue;
    line(x(tick / 1000), margins.top, x(tick / 1000), bottom, color(tick === 0 ? "--border-strong" : "--grid"));
    ctx.fillText(String(tick), x(tick / 1000), bottom + 6);
  }
  ctx.fillText("Time from event (ms)", (margins.left + right) / 2, height - 15);
  ctx.save();
  ctx.translate(13, (margins.top + bottom) / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.fillText("EEG (µV)", 0, 0);
  ctx.restore();

  ctx.lineJoin = "round";
  ctx.lineCap = "round";
  for (const index of traceIndices) {
    ctx.strokeStyle = color(series[index].color);
    ctx.lineWidth = index === 2 ? 2 : 1.55;
    ctx.beginPath();
    samples.forEach((row, point) => {
      if (point === 0) ctx.moveTo(x(row[0]), y(row[index + 1]));
      else ctx.lineTo(x(row[0]), y(row[index + 1]));
    });
    ctx.stroke();
  }

  if (selectedIndex !== null) {
    const row = samples[selectedIndex];
    line(x(row[0]), margins.top, x(row[0]), bottom, color("--muted"));
    for (const index of traceIndices) {
      ctx.fillStyle = color(series[index].color);
      ctx.beginPath();
      ctx.arc(x(row[0]), y(row[index + 1]), 3.3, 0, 2 * Math.PI);
      ctx.fill();
    }
  }
  return {left: margins.left, right};
}

function redraw() {
  if (preview) draw(heroPlot, preview.samples, views.difference, null, true);
  if (recording) mainGeometry = draw(mainPlot, recording.samples, views[mode.value], +cursor.value);
}

function showCursor() {
  if (!recording) return;
  const row = recording.samples[+cursor.value];
  const time = (1000 * row[0]).toFixed(1) + " ms";
  const values = views[mode.value].map(index =>
    studies[active].labels[index] + " " + row[index + 1].toFixed(2) + " µV"
  );
  output.textContent = [time, ...values].join(" · ");
  cursor.setAttribute("aria-valuetext", time);
  mainGeometry = draw(mainPlot, recording.samples, views[mode.value], +cursor.value);
}

function showLegend() {
  const labels = views[mode.value].map(index => {
    const item = document.createElement("span");
    item.className = series[index].key;
    item.textContent = studies[active].labels[index];
    return item;
  });
  document.getElementById("trace-legend").replaceChildren(...labels);
}

function showMetrics(summary) {
  const rows = active === "synthetic" ? [
    ["Sampling", summary.config.sample_rate_hz + " Hz"],
    ["Trials per condition", summary.config.trials_per_condition],
    ["Injected latency", summary.config.response_latency_s * 1000 + " ms"],
    ["Recovered latency", summary.detected_peak_latency_ms + " ms"],
    ["Recovered amplitude", summary.detected_peak_uv + " µV"]
  ] : [
    ["Source recording", summary.subject],
    ["Sampling", summary.sample_rate_hz + " Hz"],
    ["Frequent trials", summary.retained_trials.frequent + " / " + summary.input_trials.frequent],
    ["Rare trials", summary.retained_trials.rare + " / " + summary.input_trials.rare],
    ["Minimum (100–250 ms)", summary.detected_peak_uv + " µV"],
    ["Latency of minimum", summary.detected_peak_latency_ms + " ms"]
  ];
  metrics.replaceChildren(...rows.map(([label, value]) => {
    const row = document.createElement("div");
    const term = document.createElement("dt");
    const description = document.createElement("dd");
    term.textContent = label;
    description.textContent = value;
    row.append(term, description);
    return row;
  }));
}

async function activate(name) {
  active = name;
  recording = undefined;
  cursor.disabled = true;
  output.textContent = "";
  metrics.replaceChildren();
  mainPlot.getContext("2d").clearRect(0, 0, mainPlot.width, mainPlot.height);
  const study = studies[name];
  const error = document.getElementById("plot-error");
  error.hidden = true;
  for (const tab of tabs) {
    const selected = tab.dataset.study === name;
    tab.setAttribute("aria-selected", String(selected));
    tab.tabIndex = selected ? 0 : -1;
    if (selected) document.getElementById("plot-panel").setAttribute("aria-labelledby", tab.id);
  }
  document.getElementById("study-heading").textContent = study.title;
  document.getElementById("study-note").textContent = study.note;
  document.getElementById("study-csv").href = "data/" + name + "/waveforms.csv";
  document.getElementById("study-json").href = "data/" + name + "/summary.json";
  mainPlot.setAttribute("aria-label", study.title + " condition and difference waveforms");
  showLegend();

  try {
    const loaded = await readStudy(name);
    if (active !== name) return;
    recording = loaded;
    cursor.max = loaded.samples.length - 1;
    cursor.value = loaded.samples.findIndex(row => row[0] >= 0);
    cursor.disabled = false;
    showMetrics(loaded.summary);
    showCursor();
  } catch {
    if (active === name) error.hidden = false;
  }
}

for (const [index, tab] of tabs.entries()) {
  tab.addEventListener("click", () => activate(tab.dataset.study));
  tab.addEventListener("keydown", event => {
    const offsets = {ArrowLeft: -1, ArrowRight: 1};
    let target;
    if (event.key === "Home") target = tabs[0];
    else if (event.key === "End") target = tabs.at(-1);
    else if (event.key in offsets) target = tabs[(index + offsets[event.key] + tabs.length) % tabs.length];
    if (!target) return;
    event.preventDefault();
    target.focus();
    activate(target.dataset.study);
  });
}

mode.addEventListener("change", () => {
  showLegend();
  showCursor();
});
cursor.addEventListener("input", showCursor);
mainPlot.addEventListener("pointermove", event => {
  if (!recording || !mainGeometry || event.pointerType !== "mouse") return;
  const {left, right} = mainGeometry;
  const fraction = Math.max(0, Math.min(1, (event.offsetX - left) / (right - left)));
  const index = Math.round(fraction * (recording.samples.length - 1));
  if (+cursor.value === index) return;
  cursor.value = index;
  showCursor();
});
const observer = new ResizeObserver(redraw);
observer.observe(heroPlot);
observer.observe(mainPlot);
document.addEventListener("themechange", redraw);

activate(active).then(() => {
  preview = cache.get("erp-core-mmn");
  redraw();
});

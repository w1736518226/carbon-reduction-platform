const repository = document.querySelector("#repository");
const owner = location.hostname.match(/^([a-z0-9-]+)\.github\.io$/i)?.[1];
const project = location.pathname.split("/").filter(Boolean)[0];
if (owner && project) {
  repository.href = `https://github.com/${owner}/${project}`;
  repository.hidden = false;
}

const live = document.querySelector("#live");
const liveUrl = document.querySelector('meta[name="streamlit-url"]').content;
if (liveUrl) {
  live.href = liveUrl;
  live.hidden = false;
}

const region = document.querySelector("#region");
const metric = document.querySelector("#metric");
const summary = document.querySelector("#summary");
const series = document.querySelector("#series");
const records = window.carbonRecords;

function renderHistory() {
  const grouped = new Map();
  for (const [name, year, emissions, gdp] of records) {
    if (region.value && region.value !== name) continue;
    const total = grouped.get(year) ?? { emissions: 0, gdp: 0 };
    total.emissions += emissions;
    total.gdp += gdp;
    grouped.set(year, total);
  }
  const isIntensity = metric.value === "intensity";
  const unit = isIntensity ? "吨CO₂/万元" : "万吨CO₂";
  const numbers = new Intl.NumberFormat("zh-CN", { maximumFractionDigits: isIntensity ? 3 : 2 });
  const rows = [...grouped].sort((a, b) => a[0] - b[0]).map(([year, total]) => [
    year, isIntensity ? total.emissions / total.gdp : total.emissions
  ]);
  const maximum = Math.max(...rows.map((row) => row[1]));
  const [first, last] = [rows[0], rows.at(-1)];
  summary.textContent = `${first[0]} 年 ${numbers.format(first[1])} → ${last[0]} 年 ${numbers.format(last[1])}（${unit}）`;
  series.replaceChildren();
  for (const [year, value] of rows) {
    const row = document.createElement("div");
    row.className = "row";
    const label = document.createElement("span");
    label.textContent = year;
    const track = document.createElement("div");
    track.className = "track";
    track.setAttribute("aria-hidden", "true");
    const bar = document.createElement("div");
    bar.className = "bar";
    bar.style.width = `${100 * value / maximum}%`;
    track.append(bar);
    const number = document.createElement("span");
    number.className = "value";
    number.textContent = numbers.format(value);
    row.append(label, track, number);
    series.append(row);
  }
}

if (records?.length) {
  for (const name of new Set(records.map((row) => row[0]))) {
    region.add(new Option(name, name));
  }
  region.addEventListener("change", renderHistory);
  metric.addEventListener("change", renderHistory);
  renderHistory();
} else {
  summary.textContent = "历史数据暂时无法读取。";
}

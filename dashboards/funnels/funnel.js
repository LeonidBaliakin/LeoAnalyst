(() => {
  "use strict";

  const model = JSON.parse(document.getElementById("funnel-data").textContent);
  const lang = document.documentElement.lang === "en" ? "en" : "ru";
  const page = document.querySelector(`main [data-page-locale="${lang}"]`);
  const field = (name) => model.labels[name][lang];
  const currency = lang === "ru" ? "RUB" : "USD";
  const locale = lang === "ru" ? "ru-RU" : "en-US";
  const integer = new Intl.NumberFormat(locale);
  const percent = new Intl.NumberFormat(locale, { style: "percent", minimumFractionDigits: 1, maximumFractionDigits: 1 });
  const decimal = new Intl.NumberFormat(locale, { minimumFractionDigits: 2, maximumFractionDigits: 2, useGrouping: false });
  const find = (selector) => page.querySelector(selector);
  const select = find("[data-segment]");
  const stages = [...page.querySelectorAll("[data-stage]")];
  const rows = [...page.querySelectorAll("[data-stage-row]")];
  const segmentRows = [...page.querySelectorAll("[data-segment-row]")];
  const ratio = (numerator, denominator) => denominator ? numerator / denominator : null;
  const displayRate = (value) => value === null ? "—" : percent.format(value);
  const stageName = (index) => model.stages[index].name[lang];
  const transitionName = (index) => index ? `${stageName(index - 1)} → ${stageName(index)}` : stageName(index);
  const setText = (selector, value) => { find(selector).textContent = value; };
  let selected = 0;
  let chosen = false;

  function activeSegment() {
    const segment = model.segments.find((entry) => entry.key === select.value);
    if (segment) return segment;
    return {
      key: "all",
      name: model.labels.all,
      counts: model.stages.map((_, index) => model.segments.reduce((sum, entry) => sum + entry.counts[index], 0)),
      amounts: model.metrics.map((_, index) =>
        [0, 1].map((currencyIndex) => model.segments.reduce((sum, entry) => sum + entry.amounts[index][currencyIndex], 0))
      ),
    };
  }

  function transition(counts, index) {
    const count = counts[index];
    const previous = counts[index - 1];
    const change = index ? previous - count : null;
    return {
      count,
      step: index ? ratio(count, previous) : null,
      overall: ratio(count, counts[0]),
      change,
      loss: ratio(change, previous),
    };
  }

  function largestDrop(counts) {
    let largest = 1;
    for (let index = 2; index < counts.length; index++) {
      if (transition(counts, index).loss > transition(counts, largest).loss) largest = index;
    }
    return largest;
  }

  function renderDiagnostic(counts, largest) {
    const current = transition(counts, selected);
    setText("[data-transition]", transitionName(selected));
    setText("[data-transition-rate]", displayRate(current.step));
    setText("[data-transition-lost]", selected ? `${integer.format(current.change)} · ${displayRate(current.loss)}` : "—");
    setText("[data-action-note]", model.stages[selected].action[lang]);
    setText("[data-bottleneck]", `${transitionName(largest)} · ${displayRate(transition(counts, largest).loss)}`);
    stages.forEach((button, index) => button.setAttribute("aria-pressed", String(index === selected)));
  }

  function render() {
    const segment = activeSegment();
    const counts = segment.counts;
    const largest = largestDrop(counts);
    if (!chosen) selected = largest;
    setText('[data-kpi="start"]', integer.format(counts[0]));
    setText('[data-kpi="end"]', integer.format(counts.at(-1)));
    setText('[data-kpi="conversion"]', displayRate(ratio(counts.at(-1), counts[0])));

    stages.forEach((button, index) => {
      const current = transition(counts, index);
      const number = integer.format(current.count);
      const overall = displayRate(current.overall);
      button.querySelector("[data-stage-count]").textContent = number;
      button.querySelector("[data-stage-rate]").textContent = overall;
      button.querySelector(".bar").style.setProperty("--value", `${100 * (current.overall ?? 0)}%`);
      const cells = rows[index].cells;
      cells[1].textContent = number;
      cells[2].textContent = displayRate(current.step);
      cells[3].textContent = overall;
      cells[4].textContent = current.change === null ? "—" : integer.format(current.change);
    });
    segmentRows.forEach((row) => {
      if (row.dataset.segmentRow === segment.key) row.setAttribute("aria-current", "true");
      else row.removeAttribute("aria-current");
    });
    renderDiagnostic(counts, largest);
  }

  function download() {
    const segment = activeSegment();
    const csv = [
      [model.title[lang]],
      [field("demo")],
      [model.dimension[lang], segment.name[lang]],
      [],
      ["stage", "count", "step", "overall", "lost"].map(field),
    ];
    segment.counts.forEach((count, index) => {
      const current = transition(segment.counts, index);
      csv.push([stageName(index), count, current.step === null ? "" : displayRate(current.step), displayRate(current.overall), current.change]);
    });

    if (model.metrics.length) {
      const amounts = segment.amounts.map((amount) => amount[lang === "ru" ? 0 : 1]);
      csv.push([]);
      model.metrics.forEach((metric, index) => csv.push([metric[lang], amounts[index], currency]));
      if (model.roas) {
        const value = ratio(amounts[1], amounts[0]);
        csv.push([field("roas"), value === null ? "" : decimal.format(value)]);
      }
    }

    const separator = lang === "ru" ? ";" : ",";
    const lines = csv.map((row) => row.map((value) => `"${String(value ?? "").replaceAll('"', '""')}"`).join(separator));
    const blob = new Blob(["\ufeff", lines.join("\r\n"), "\r\n"], { type: "text/csv;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = `analyticsbuild-${model.slug}-${segment.key}-${lang}.csv`;
    document.body.append(link);
    link.click();
    link.remove();
    window.setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  stages.forEach((button, index) => {
    button.disabled = false;
    button.addEventListener("click", () => {
      chosen = true;
      selected = index;
      const { counts } = activeSegment();
      renderDiagnostic(counts, largestDrop(counts));
    });
  });
  select.addEventListener("change", render);
  find("[data-export]").addEventListener("click", download);
  render();
  find("[data-toolbar]").hidden = false;
})();

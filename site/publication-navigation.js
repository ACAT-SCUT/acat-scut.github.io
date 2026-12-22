(() => {
  const controls = document.querySelector(".catalog-controls");
  const list = document.querySelector(".catalog-list");
  if (!controls || !list) return;

  const buttons = [...controls.querySelectorAll("[data-topic]")];
  const input = controls.querySelector("#catalog-query");
  const selected = controls.querySelector("#featured");
  const yearControl = controls.querySelector("#catalog-year");
  const status = document.querySelector(".catalog-count");
  const legend = document.querySelector(".contribution-key");
  const empty = document.querySelector(".catalog-empty");
  const years = [...list.querySelectorAll(".catalog-year")];
  const entries = years.map(section => ({
    section,
    records: [...section.querySelectorAll(".catalog-record")].map(record => ({
      record,
      text: [
        ...[...record.querySelectorAll(".catalog-title, .catalog-authors, .catalog-venue")]
          .map(element => element.textContent),
        record.dataset.alias || "",
      ].join(" ").normalize("NFKC").toLocaleLowerCase(),
    })),
  }));
  const validTopics = new Set(buttons.map(button => button.dataset.topic));
  const validYears = new Set([...yearControl.options].map(option => option.value));
  let activeTopic = "";

  function refresh() {
    const words = input.value.normalize("NFKC").toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
    let count = 0;
    for (const { section, records } of entries) {
      let hasVisibleRecord = false;
      for (const { record, text } of records) {
        const topics = record.dataset.topics.split(" ").filter(Boolean);
        const matchesTopic = !activeTopic
          || (activeTopic === "other" ? !topics.length : topics.includes(activeTopic));
        const match = matchesTopic && (!selected.checked || record.hasAttribute("data-selected"))
          && (!yearControl.value || yearControl.value === section.dataset.year)
          && words.every(word => text.includes(word));
        record.hidden = !match;
        if (match) {
          count++;
          hasVisibleRecord = true;
        }
      }
      section.hidden = !hasVisibleRecord;
    }
    for (const button of buttons) {
      button.setAttribute("aria-pressed", String(button.dataset.topic === activeTopic));
    }
    status.textContent = count === Number(status.dataset.total)
      ? `共 ${count} 条`
      : `显示 ${count} 条，共 ${status.dataset.total} 条`;
    legend.hidden = !list.querySelector(".catalog-record:not([hidden]) .catalog-authors sup");
    empty.hidden = count !== 0;
  }

  function readLocation() {
    const params = new URLSearchParams(location.search);
    selected.checked = params.get("featured") === "1";
    const legacy = location.hash.match(/^#papers-(power|scheduling|llm|ts|fl)(?:-(\d{4}))?$/);
    const topic = params.get("topic") || legacy?.[1] || "";
    const year = params.get("year") || legacy?.[2] || "";
    activeTopic = validTopics.has(topic) ? topic : "";
    yearControl.value = validYears.has(year) ? year : "";
    input.value = params.get("q") || "";
    refresh();
    const fragment = document.getElementById(location.hash.slice(1));
    if (fragment?.matches(".catalog-record") && fragment.hidden) {
      activeTopic = "";
      yearControl.value = "";
      selected.checked = false;
      input.value = "";
      refresh();
    }
  }

  function writeLocation() {
    const url = new URL(location.href);
    url.hash = "";
    for (const [key, value] of [["featured", selected.checked ? "1" : ""], ["topic", activeTopic], ["year", yearControl.value], ["q", input.value.trim()]]) {
      if (value) url.searchParams.set(key, value);
      else url.searchParams.delete(key);
    }
    history.replaceState(null, "", url);
    refresh();
  }

  buttons.forEach(button => button.addEventListener("click", () => {
    activeTopic = button.dataset.topic;
    writeLocation();
  }));
  selected.addEventListener("change", writeLocation);
  input.addEventListener("input", writeLocation);
  yearControl.addEventListener("change", writeLocation);
  window.addEventListener("popstate", readLocation);
  window.addEventListener("hashchange", readLocation);
  readLocation();
  controls.hidden = false;
})();

(() => {
  const guide = document.body.classList.contains("guide");
  const input = document.getElementById("source-search");
  const rows = [...document.querySelectorAll("[data-source-row]")];
  const status = document.getElementById("search-status");
  function filterSources() {
    const words = (input?.value || "").trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let count = 0;
    rows.forEach((row) => {
      row.hidden = !words.every((word) => row.textContent.toLocaleLowerCase().includes(word));
      if (!row.hidden) count++;
    });
    document.querySelectorAll("[data-source-group]").forEach((group) => {
      const visible = [...group.querySelectorAll("[data-source-row]")].some((row) => !row.hidden);
      group.hidden = !visible;
      const heading = document.getElementById(group.getAttribute("aria-labelledby"));
      if (heading) heading.hidden = !visible;
    });
    if (status)
      status.textContent = count
        ? `${count} of ${rows.length} source rows shown. Calculations and PDF excerpts remain below.`
        : "No matching source rows. Try a year, a shorter term, or Clear search.";
  }
  input?.addEventListener("input", filterSources);
  document.getElementById("clear-search")?.addEventListener("click", () => {
    input.value = "";
    filterSources();
    input.focus();
  });
  function reveal() {
    let id;
    try {
      id = decodeURIComponent(location.hash.slice(1));
    } catch {
      return;
    }
    const el = document.getElementById(id);
    if (!el) return;
    if (el.closest("[data-source-row]") && input) {
      input.value = "";
      filterSources();
    }
    for (let p = el.parentElement; p; p = p.parentElement)
      if (p.tagName === "DETAILS") p.open = true;
    if (el.tagName === "DETAILS") el.open = true;
    el.setAttribute("tabindex", "-1");
    el.focus({ preventScroll: true });
    el.scrollIntoView({ block: "start", behavior: "instant" });
  }
  window.addEventListener("hashchange", reveal);
  if (location.hash) reveal();
  let printState = null;
  function preparePrint() {
    if (printState) return;
    printState = {
      details: [...document.querySelectorAll("details")].map((el) => [el, el.open]),
      query: input?.value || "",
    };
    if (input) {
      input.value = "";
      filterSources();
    }
    const include = !guide || !!document.getElementById("print-excerpts")?.checked;
    if (guide) document.body.dataset.printExcerpts = include ? "yes" : "no";
    printState.details.forEach(([el]) => {
      if (include) el.open = true;
    });
  }
  function restorePrint() {
    if (!printState) return;
    printState.details.forEach(([el, open]) => (el.open = open));
    if (input) {
      input.value = printState.query;
      filterSources();
    }
    printState = null;
  }
  window.addEventListener("beforeprint", preparePrint);
  window.addEventListener("afterprint", restorePrint);
  document.getElementById("print-page")?.addEventListener("click", () => window.print());
  document.querySelectorAll("[data-enhanced]").forEach((el) => (el.hidden = false));
})();

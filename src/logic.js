/* Pure functions shared by the browser and the dependency-free Node test suite. */
((root) => {
  "use strict";
  const normalize = (text) => text.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  function formatScore(results, total) {
    const correct = [...results.values()].filter(Boolean).length;
    return `${correct} de ${total} corretas` + (results.size ? ` · ${results.size} respondidas` : "");
  }
  function evaluateAnswer(expected, selected) {
    if (selected === null || selected === undefined || selected === "") return null;
    return String(expected) === String(selected);
  }
  const api = { normalize, formatScore, evaluateAnswer };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.LatinStudyLogic = Object.freeze(api);
})(globalThis);

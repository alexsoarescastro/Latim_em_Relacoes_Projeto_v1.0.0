/* No network requests, dependencies, storage, or generative model at runtime. */
(() => {
  "use strict";
  const all = (selector) => [...document.querySelectorAll(selector)];
  const topics = all(".topic");
  const questions = all(".question");
  const search = document.querySelector("#search");
  const { normalize, formatScore, evaluateAnswer } = globalThis.LatinStudyLogic;
  const searchable = new Map(topics.map((topic) => [topic, normalize(topic.textContent)]));
  all(".needs-js").forEach((element) => { element.hidden = false; });

  function filterTopics() {
    const query = normalize(search.value.trim());
    let visible = 0;
    topics.forEach((topic) => {
      topic.hidden = Boolean(query) && !searchable.get(topic).includes(query);
      if (!topic.hidden) visible += 1;
    });
    document.querySelector("#searchStatus").textContent = query ? `${visible} seções encontradas` : "";
    document.querySelector("#empty").hidden = visible !== 0;
  }
  search.addEventListener("input", filterTopics);
  all('a[href^="#"]').forEach((link) => link.addEventListener("click", () => {
    search.value = "";
    filterTopics();
  }));

  const expand = document.querySelector("#expand");
  function syncExpand() {
    const expanded = all("details").every((detail) => detail.open);
    expand.setAttribute("aria-expanded", String(expanded));
    expand.textContent = expanded ? "Recolher análises" : "Abrir análises";
  }
  expand.addEventListener("click", () => {
    const open = !all("details").every((detail) => detail.open);
    all("details").forEach((detail) => { detail.open = open; });
    syncExpand();
  });
  all("details").forEach((detail) => detail.addEventListener("toggle", syncExpand));

  // Print the complete guide, then restore the reader's exact filter/details state.
  let printState = null;
  window.addEventListener("beforeprint", () => {
    if (printState) return;
    printState = {
      sections: topics.map((topic) => topic.hidden),
      details: all("details").map((detail) => detail.open),
    };
    topics.forEach((topic) => { topic.hidden = false; });
    all("details").forEach((detail) => { detail.open = true; });
  });
  window.addEventListener("afterprint", () => {
    if (!printState) return;
    topics.forEach((topic, i) => { topic.hidden = printState.sections[i]; });
    all("details").forEach((detail, i) => { detail.open = printState.details[i]; });
    printState = null;
    syncExpand();
  });
  document.querySelector("#print").addEventListener("click", () => window.print());

  const results = new Map();
  const score = document.querySelector("#score");
  function updateScore() {
    score.textContent = formatScore(results, questions.length);
  }
  questions.forEach((question) => {
    const message = question.querySelector(".feedback");
    question.querySelector(".check").addEventListener("click", () => {
      const choice = question.querySelector("input:checked");
      if (!choice) {
        message.textContent = "Escolha uma alternativa antes de conferir.";
        message.classList.remove("good");
        return;
      }
      const correct = evaluateAnswer(question.dataset.answer, choice.value);
      results.set(question.id, correct);
      message.classList.toggle("good", correct);
      message.textContent = (correct ? "Correto. " : "Reveja a análise. ") +
        question.querySelector(".explanation").textContent;
      updateScore();
    });
    // A changed choice needs checking again; never show stale feedback or score.
    question.addEventListener("change", () => {
      results.delete(question.id);
      message.textContent = "";
      message.classList.remove("good");
      updateScore();
    });
  });
  document.querySelector("#reset").addEventListener("click", () => {
    results.clear();
    all(".question input").forEach((input) => { input.checked = false; });
    all(".feedback").forEach((message) => {
      message.textContent = "";
      message.classList.remove("good");
    });
    all(".question details").forEach((detail) => { detail.open = false; });
    updateScore();
    syncExpand();
  });

  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
      const current = entries.find((entry) => entry.isIntersecting);
      if (!current) return;
      all("nav a").forEach((link) => {
        const active = link.hash === `#${current.target.id}`;
        link.classList.toggle("active", active);
        if (active) link.setAttribute("aria-current", "location");
        else link.removeAttribute("aria-current");
      });
    }, { rootMargin: "-5% 0px -75% 0px" });
    topics.forEach((topic) => observer.observe(topic));
  }
  function updateProgress() {
    const page = document.documentElement;
    const distance = page.scrollHeight - page.clientHeight;
    document.querySelector(".progress").style.width = `${distance > 0 ? 100 * page.scrollTop / distance : 0}%`;
  }
  window.addEventListener("scroll", updateProgress, { passive: true });
  updateProgress();
})();

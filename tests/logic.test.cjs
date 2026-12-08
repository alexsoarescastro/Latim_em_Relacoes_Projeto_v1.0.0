const { test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { normalize, formatScore, evaluateAnswer } = require("../src/logic.js");

test("search accepts Portuguese accents and case differences", () => {
  assert.equal(normalize("DÊITICOS · expansão"), "deiticos · expansao");
});
test("search handles decomposed Unicode and Latin vowel quantities", () => {
  assert.equal(normalize("de\u0302iticos"), normalize("dêiticos"));
  assert.equal(normalize("RĒGĒS"), "reges");
});
test("normalization preserves letters and numbers (legacy regression)", () => {
  assert.equal(normalize("reddetis 123, futuro"), "reddetis 123, futuro");
});
test("unaccented query finds an actual lesson fragment", () => {
  const topic = fs.readFileSync(path.join(__dirname, "../content/topics/t7.html"), "utf8");
  assert.ok(normalize(topic).includes(normalize("deiticos")));
});
test("empty quiz has zero correct and no answered suffix", () => {
  assert.equal(formatScore(new Map(), 16), "0 de 16 corretas");
});
test("score counts correct answers separately from attempted answers", () => {
  assert.equal(formatScore(new Map([["q0", true], ["q1", false]]), 16), "1 de 16 corretas · 2 respondidas");
});
test("retrying a question replaces the result without increasing attempts", () => {
  const results = new Map([["q0", false]]);
  results.set("q0", true);
  assert.equal(formatScore(results, 16), "1 de 16 corretas · 1 respondidas");
});
test("score follows the size of an edited question bank", () => {
  assert.equal(formatScore(new Map([["q0", true]]), 3), "1 de 3 corretas · 1 respondidas");
});
test("an unanswered question is not scored as an incorrect answer", () => {
  for (const selected of [null, undefined, ""]) assert.equal(evaluateAnswer(0, selected), null);
});
test("HTML radio values and JSON answer indices compare correctly", () => {
  assert.equal(evaluateAnswer(0, "0"), true);
  assert.equal(evaluateAnswer(1, "0"), false);
});
test("all current questions have exactly one selectable correct answer", () => {
  const questions = JSON.parse(fs.readFileSync(path.join(__dirname, "../content/questions.json"), "utf8"));
  for (const question of questions) {
    const results = question.options.map((_, i) => evaluateAnswer(question.answer, String(i)));
    assert.equal(results.filter(Boolean).length, 1, question.id);
  }
});

"""Structural and reproducibility checks. These do not certify Latin scholarship."""
import copy
import importlib.util
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("builder", ROOT / "tools/build.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.tags = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class GuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = builder.build()
        cls.text = cls.data.decode("utf-8")
        cls.doc = Document(cls.text)
        cls.questions = builder.read_json(ROOT / "content/questions.json")

    def test_committed_html_matches_sources(self):
        self.assertEqual((ROOT / "index.html").read_bytes(), self.data)

    def test_build_is_deterministic(self):
        self.assertEqual(self.data, builder.build())

    def test_build_from_another_directory(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "nested" / "guide.html"
            subprocess.run([sys.executable, str(ROOT / "tools/build.py"), "--output", str(output)], cwd=folder, check=True, capture_output=True)
            self.assertEqual(self.data, output.read_bytes())

    def test_all_anchor_targets_exist_and_ids_are_unique(self):
        ids = [attrs["id"] for _, attrs in self.doc.tags if "id" in attrs]
        self.assertFalse([i for i, count in Counter(ids).items() if count != 1])
        for tag, attrs in self.doc.tags:
            if tag == "a" and attrs.get("href", "").startswith("#"):
                self.assertIn(attrs["href"][1:], ids)

    def test_coverage_and_inventory(self):
        self.assertEqual({q["topic"] for q in self.questions}, set(range(8)))
        self.assertEqual(len(self.questions), 16)
        self.assertEqual(sum(tag == "table" for tag, _ in self.doc.tags), 28)
        self.assertEqual(sum(attrs.get("class") == "example" for _, attrs in self.doc.tags), 22)

    def test_no_runtime_external_assets(self):
        for tag, attrs in self.doc.tags:
            self.assertNotIn("src", attrs, f"unexpected external asset: {tag}")
            if tag == "link":
                self.fail("self-contained page must not load external styles or fonts")
        self.assertNotRegex(self.text, r"url\(\s*['\"]?https?://")
        script = (ROOT / "src/app.js").read_text()
        for api in ("fetch(", "XMLHttpRequest", "sendBeacon", "localStorage", "sessionStorage", "WebSocket"):
            self.assertNotIn(api, script)

    def test_no_unresolved_template_tokens_or_personal_paths(self):
        self.assertNotRegex(self.text, r"@@[A-Z_]+@@")
        self.assertNotIn("/Users/", self.text)
        self.assertNotIn("plugin://", self.text)

    def test_accessibility_structure(self):
        self.assertIn(("html", {"lang": "pt-BR"}), self.doc.tags)
        self.assertEqual(sum(tag == "main" for tag, _ in self.doc.tags), 1)
        self.assertEqual(sum(tag == "h1" for tag, _ in self.doc.tags), 1)
        self.assertEqual(sum(tag == "legend" for tag, _ in self.doc.tags), len(self.questions))
        for tag, attrs in self.doc.tags:
            if tag == "th":
                self.assertEqual(attrs.get("scope"), "col")

    def test_editorial_data_validation(self):
        builder.validate_questions(self.questions)
        for field, bad in (("answer", -1), ("answer", 3), ("answer", True), ("options", ["same", "same"]), ("explanation", ""), ("topic", 8)):
            questions = copy.deepcopy(self.questions)
            questions[0][field] = bad
            with self.subTest(field=field, bad=bad), self.assertRaises(ValueError):
                builder.validate_questions(questions)
        with self.assertRaises(ValueError):
            builder.validate_questions(self.questions + [self.questions[0]])

    def test_quiz_text_is_escaped(self):
        questions = copy.deepcopy(self.questions[:1])
        questions[0]["prompt"] = '<img src=x onerror="alert(1)">'
        rendered = builder.render_quiz(questions)
        self.assertNotIn("<img", rendered)
        self.assertIn("&lt;img", rendered)

    def test_check_detects_stale_output(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "stale.html"
            output.write_text("stale", encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "tools/build.py"), "--output", str(output), "--check"], capture_output=True)
            self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()

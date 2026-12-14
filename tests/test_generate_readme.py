import copy
import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

from scripts import generate_readme as generator


def sample_data():
    return {
        "meta": {
            "title": "World Models",
            "subtitle": "中文介绍",
            "subtitle_en": "English introduction",
            "description": "中文说明。",
            "description_en": "English description.",
            "updated": "2026-10-08",
        },
        "categories": [{"id": "driving", "name": "自动驾驶", "name_en": "Autonomous Driving"}],
        "papers": [{
            "title": "Demo: An Interactive Model",
            "short": "Demo",
            "category": "driving",
            "year": 2025,
            "venue": "ICLR 2026 (Oral)",
            "org": "中文机构",
            "org_en": "Example Institute",
            "features": {"action": True, "closedloop": True},
            "links": {"arxiv": "2501.00001", "code": "https://example.org/code"},
            "note": "预测 | 控制，得分 80.2。",
            "note_en": "Prediction | control, scoring 80.2.",
        }],
    }


class BilingualReadmeTests(unittest.TestCase):
    def test_localized_rendering_keeps_research_metadata(self):
        data = sample_data()
        zh = generator.render_readme(data, "zh")
        en = generator.render_readme(data, "en")
        self.assertIn("**简体中文** | [English](README.en.md)", zh)
        self.assertIn("[简体中文](README.md) | **English**", en)
        self.assertIn("CONTRIBUTING.en.md", en)
        self.assertIn("(#autonomous-driving)", en)
        self.assertIn("(papers/driving.md)", zh)
        self.assertIn("(papers/driving.en.md)", en)
        # A new paper must be visible even before it has a research topic.
        zh = generator.render_catalogue(data, data["categories"][0], "zh")
        en = generator.render_catalogue(data, data["categories"][0], "en")
        self.assertIn("## 其他论文", zh)
        self.assertIn("## Other papers", en)
        self.assertIn("中文机构", zh)
        self.assertIn("Example Institute", en)
        self.assertIn(r"Prediction \| control, scoring 80.2.", en)
        for content in (zh, en):
            self.assertIn("**Demo**: An Interactive Model", content)
            self.assertIn("ICLR (2025-1, Oral)", content)
            self.assertIn("🎮 🔁", content)
            self.assertIn("https://arxiv.org/abs/2501.00001", content)
            self.assertIn("2026-10-08", content)
        self.assertEqual(data, sample_data())

    def test_venue_uses_only_months_matching_the_first_publication_year(self):
        paper = {"venue": "arXiv", "year": 2026}
        self.assertEqual(generator.render_venue(paper), "arXiv (2026)")
        for arxiv_id, expected in (
            ("2610.00001v2", "arXiv (2026-10)"),
            ("2613.00001", "arXiv (2026)"),
            ("2510.00001", "arXiv (2026)"),
        ):
            with self.subTest(arxiv_id=arxiv_id):
                paper["links"] = {"arxiv": arxiv_id}
                self.assertEqual(generator.render_venue(paper), expected)

    def test_generation_preserves_both_files_if_a_translation_is_missing(self):
        data = sample_data()
        del data["papers"][0]["note_en"]
        with tempfile.TemporaryDirectory() as directory:
            paths = {language: Path(directory) / name for language, name in (("zh", "README.md"), ("en", "README.en.md"))}
            for path in paths.values():
                path.write_text("Existing document", encoding="utf-8")
            with patch.object(generator, "load_data", return_value=data), patch.object(generator, "README_FILES", paths):
                with self.assertRaisesRegex(SystemExit, "note_en.*Demo"):
                    generator.main()
            for path in paths.values():
                self.assertEqual(path.read_text(encoding="utf-8"), "Existing document")

    def test_english_organization_fallback_and_translation_requirements(self):
        data = sample_data()
        del data["papers"][0]["org_en"]
        with self.assertRaisesRegex(ValueError, "org_en.*Demo"):
            generator.render_readme(data, "en")
        data["papers"][0]["org_en"] = "   "
        with self.assertRaisesRegex(ValueError, "org_en.*Demo"):
            generator.render_readme(data, "en")
        del data["papers"][0]["org_en"]
        data["papers"][0]["org"] = "Example Institute"
        self.assertIn("Example Institute", generator.render_catalogue(data, data["categories"][0], "en"))
        for field in ("subtitle_en", "description_en"):
            missing = copy.deepcopy(data)
            missing["meta"][field] = ""
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, field):
                generator.render_readme(missing, "en")
        data["papers"][0]["category"] = "unknown"
        with self.assertRaisesRegex(ValueError, "Unknown category"):
            generator.render_readme(data, "zh")

    def test_invalid_references_are_rejected_before_rendering(self):
        data = sample_data()
        topic = dict(id="planning", category="driving", name="规划", name_en="Planning",
                     question="如何规划？", question_en="How to plan?", papers=["2501.00001"])
        for bad_topic in (dict(topic, category="embodied"), dict(topic, papers=["missing"]),
                          dict(topic, papers=topic["papers"] * 2), dict(topic, question_en="")):
            with self.subTest(topic=bad_topic), self.assertRaises(ValueError):
                generator.render_readme(dict(data, topics=[bad_topic]))
        item = dict(id="2501.00001", guide="导读", guide_en="Introduction")
        for reading in ([dict(item, id="missing")], [item, item], [dict(item, focus="规划")]):
            with self.subTest(reading=reading), self.assertRaises(ValueError):
                generator.render_readme(dict(data, reading=reading))


class RepositoryGuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = generator.load_data()
        cls.files = generator.generate_files(cls.data)
        cls.papers = {generator.paper_id(p): p for p in cls.data["papers"]}

    def test_checked_in_outputs_match_generator(self):
        for path, expected in self.files.items():
            with self.subTest(path=path):
                self.assertTrue(path.is_file() and path.read_text(encoding="utf-8") == expected,
                                f"Run python3 scripts/generate_readme.py to update {path.name}")

    def test_homepages_show_only_selected_papers_and_credit_the_survey(self):
        guides = self.data["reading"]
        self.assertTrue(guides)
        self.assertLess(len(guides), len(self.papers))
        for lang, path in generator.README_FILES.items():
            home = self.files[path]
            self.assertNotIn(generator.TEXT[lang]["table_header"], home)
            self.assertIn(f"**{len(self.papers)}**", home)
            self.assertEqual(home.count('src="assets/wam-survey.png"'), 1)
            self.assertIn("https://arxiv.org/pdf/2609.16074v1#page=1", home)
            self.assertIn("docs/index.html", home)
            url = self.data["meta"]["library_url"] + ("#lang=en" if lang == "en" else "")
            self.assertIn(f"]({url})", home)
            ids = re.findall(r"\]\(https://arxiv.org/abs/([^)]+)\)", home)
            self.assertCountEqual(ids, [g["id"] for g in guides] + [g["id"] for g in guides if g.get("pick")])
            for g in guides:
                self.assertIn(generator.localized(g, "guide", lang), home)

    def test_timelines_label_the_selected_papers_and_years(self):
        milestones = [g for g in self.data["reading"] if g.get("focus")]
        self.assertTrue(milestones)
        for lang, path in generator.README_FILES.items():
            timeline = "docs/timeline.en.svg" if lang == "en" else "docs/timeline.svg"
            self.assertIn(f"]({timeline})", self.files[path])
            svg = ET.fromstring(self.files[generator.ROOT / timeline])
            labels = [el.text for el in svg.iter("{http://www.w3.org/2000/svg}text")]
            for g in milestones:
                paper = self.papers[g["id"]]
                self.assertIn(str(paper["year"]), labels)
                self.assertIn(paper["short"], labels)
                self.assertIn(generator.localized(g, "focus", lang), labels)

    def test_catalogues_preserve_all_papers_links_and_capabilities(self):
        for cat in self.data["categories"]:
            papers = [p for p in self.data["papers"] if p["category"] == cat["id"]]
            rows = {}
            for lang, home in generator.README_FILES.items():
                path = "papers/" + generator.filename(cat["id"], lang)
                catalogue = self.files[generator.ROOT / path]
                browse = generator.TEXT[lang]["browse"].format(count=len(papers))
                self.assertIn(f"[{browse}]({path})", self.files[home])
                self.assertIn(f"**{len(papers)}**", catalogue)
                rows[lang] = [line for line in catalogue.splitlines() if line.startswith("| **")]
                self.assertCountEqual(rows[lang], [generator.render_paper_row(p, lang) for p in papers])
                for t in self.data["topics"]:
                    if t["category"] != cat["id"]:
                        continue
                    name = generator.localized(t, "name", lang)
                    self.assertIn(f"{generator.localized(t, 'question', lang)} | {len(t['papers'])} |", catalogue)
                    section = catalogue.split(f"\n## {name}\n")[1].split("\n## ")[0]
                    self.assertCountEqual(re.findall(r"\]\(https://arxiv.org/abs/([^)]+)\)", section), t["papers"])
            for zh, en in zip(rows["zh"], rows["en"]):
                self.assertEqual(re.findall(r"\]\((https?://[^)]+)\)", zh), re.findall(r"\]\((https?://[^)]+)\)", en))
                self.assertEqual(re.findall(r"[🎮⚡🔁⏳]", zh), re.findall(r"[🎮⚡🔁⏳]", en))
                self.assertEqual(zh.split(" | ", 2)[:2], en.split(" | ", 2)[:2])

    def test_search_index_preserves_source_data_and_topic_membership(self):
        script = self.files[generator.ROOT / "docs/library.js"].strip()
        self.assertTrue(script.startswith("window.LIBRARY=") and script.endswith(";"))
        library = json.loads(script.split("=", 1)[1][:-1])
        self.assertEqual(library["updated"], self.data["meta"]["updated"])
        self.assertEqual(library["categories"], self.data["categories"])
        self.assertEqual(library["reading"], self.data["reading"])
        topics = {pid: t["id"] for t in self.data["topics"] for pid in t["papers"]}
        expected = [{k: v for k, v in t.items() if k != "papers"} for t in self.data["topics"]]
        self.assertEqual(library["topics"], expected)
        self.assertCountEqual([generator.paper_id(p) for p in library["papers"]], list(self.papers))
        for record in library["papers"]:
            pid = generator.paper_id(record)
            source = {k: v for k, v in self.papers[pid].items() if not k.startswith("_")}
            self.assertEqual(record, dict(source, topic=topics.get(pid, ""), publication=generator.render_venue(source)))

    def test_repository_local_links_and_images_exist_and_anchors_resolve(self):
        documents = {path: text for path, text in self.files.items() if path.suffix == ".md"}
        for name in ("CONTRIBUTING.md", "CONTRIBUTING.en.md"):
            path = generator.ROOT / name
            documents[path] = path.read_text(encoding="utf-8")
        anchors = {path: {generator.github_anchor(h) for h in re.findall(r"^#+ (.+)$", text, re.M)}
                   for path, text in documents.items()}
        for path, content in documents.items():
            if path.name.endswith(".en.md") and path in self.files:
                self.assertIsNone(generator.CJK.search(content.replace("简体中文", "")), path)
            for markdown, html in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"', content):
                link = markdown or html
                if link.startswith(("https://", "http://")):
                    continue
                name, _, anchor = link.partition("#")
                target = (path.parent / name).resolve() if name else path
                self.assertTrue(target in self.files or target.exists(), f"{path}: {link}")
                if anchor and target == generator.ROOT / "docs/index.html":
                    self.assertEqual(anchor, "lang=en")
                elif anchor:
                    self.assertIn(anchor, anchors[target], f"{path}: {link}")


if __name__ == "__main__":
    unittest.main()

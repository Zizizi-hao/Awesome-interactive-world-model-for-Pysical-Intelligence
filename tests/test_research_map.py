import copy
import json
import re
import unittest

from scripts import generate_readme as generator
from scripts import research_map


class ResearchMapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = generator.load_data()
        cls.papers = {generator.paper_id(p): p for p in cls.data["papers"]}

    def setUp(self):
        self.research = copy.deepcopy(self.data["research"])
        self.guide = self.research["guides"]["Q4"]
        self.entry = self.guide["papers"][0]
        self.paper = copy.deepcopy(self.papers[self.entry["arxiv"]])
        self.papers = {**self.papers, self.entry["arxiv"]: self.paper}

    def assert_invalid(self, item, **changes):
        original = item.copy()
        item.update(changes)
        with self.assertRaises(ValueError):
            research_map.validate(self.research, self.papers)
        item.clear()
        item.update(original)

    def test_map_connects_ten_questions_directly_to_papers(self):
        self.assertEqual(len(self.research["groups"]), 4)
        questions = research_map.questions(self.research)
        self.assertEqual([q["id"] for q in questions], [f"Q{i}" for i in range(1, 11)])
        self.assertNotIn("levels", self.research)
        for q in questions:
            self.assertNotIn("subquestions", q)
        for guide in self.research["guides"].values():
            self.assertNotIn("assessments", guide)
            for item in guide["papers"]:
                self.assertNotIn("primary_question", item)
                self.assertNotIn("secondary_questions", item)

    def test_unique_question_and_paper_references(self):
        self.assert_invalid(research_map.questions(self.research)[0], id="Q2")
        self.assert_invalid(self.guide, id="Q4.1")
        self.assert_invalid(self.entry, arxiv="9999.99999")
        self.assert_invalid(self.guide, papers=[])
        self.assert_invalid(self.paper, question_id="Q11")
        self.assert_invalid(self.paper, question_id="Q4.2")
        self.assert_invalid(self.paper, question_id="Q3")
        other = self.research["guides"]["Q5"]
        self.assert_invalid(other, papers=other["papers"] + [self.entry])

    def test_translation_and_source_integrity(self):
        self.assert_invalid(self.guide, reviewed="2026-02-30")
        self.assert_invalid(self.guide, progress_en="")
        self.assert_invalid(self.paper, problem="")
        self.assert_invalid(self.paper, problem_en="")
        self.assert_invalid(self.entry, method_en="中文")
        self.assert_invalid(self.entry, results_en=self.entry["results_en"] + " 99.5%")
        self.assert_invalid(self.entry, source=self.entry["source"].split("#")[0])
        self.assert_invalid(self.entry, limitation_source="https://arxiv.org/pdf/9999.99999v1#page=2")

    def test_question_lists_show_the_first_publication_month(self):
        paper = {"year": 2025, "links": {"arxiv": "2501.03575"}}
        self.assertEqual(research_map.publication_date(paper), "2025-01")
        self.assertEqual(research_map.publication_date(dict(paper, year=2024)), "2024")
        for lang in ("zh", "en"):
            pages = research_map.render(self.research, self.papers, lang, generator.github_anchor, None)
            for q in research_map.questions(self.research):
                page = pages[research_map.filename(q["id"], lang)]
                dates = re.findall(r"^- (\d{4}-\d\d) · ", page, re.M)
                self.assertEqual(dates, sorted(dates, reverse=True))
                reviewed = self.research["guides"].get(q["id"], {}).get("papers", [])
                total = sum(p["question_id"] == q["id"] for p in self.papers.values())
                self.assertEqual(len(dates), total - len(reviewed))

    def test_every_paper_has_one_bilingual_problem_on_the_right_page(self):
        known = {q["id"] for q in research_map.questions(self.research)}
        for lang in ("zh", "en"):
            pages = research_map.render(self.research, self.papers, lang, generator.github_anchor, None)
            index = pages[research_map.filename("", lang)]
            all_ids = []
            for question in research_map.questions(self.research):
                key = question["id"]
                name = research_map.filename(key, lang)
                self.assertIn(f"[{research_map.title(question, lang)}]({name})", index)
                ids = re.findall(r"https://arxiv.org/abs/([\d.]+)", pages[name])
                all_ids.extend(ids)
                for pid in ids:
                    p = self.papers[pid]
                    self.assertEqual(p["question_id"], key)
                    problem = generator.localized(p, "problem", lang)
                    self.assertEqual(pages[name].count(problem), 1)
                    self.assertIn(problem, generator.render_paper_row(p, lang))
            self.assertCountEqual(all_ids, self.papers.keys())
            problems = [generator.localized(p, "problem", lang) for p in self.papers.values()]
            self.assertEqual(len(problems), len(set(problems)))
        self.assertEqual({p["question_id"] for p in self.papers.values()}, known)

    def test_both_guides_preserve_evidence_pages_and_date_order(self):
        files = generator.generate_files(self.data)
        for key, guide in self.research["guides"].items():
            papers = sorted(guide["papers"], key=lambda item: item["arxiv"])
            expected = [p["source"] for p in papers]
            expected += [p["limitation_source"] for p in papers if "limitation_source" in p]
            for lang in ("zh", "en"):
                path = generator.ROOT / "questions" / research_map.filename(key, lang)
                text = files[path]
                self.assertCountEqual(re.findall(r"https://arxiv.org/pdf/[^)]+", text), expected)
                times = [text.index(generator.localized(p, "milestone", lang)) for p in papers]
                self.assertEqual(times, sorted(times))
                self.assertIn(guide["reviewed"], text)
                self.assertIn(generator.localized(guide, "progress", lang), text)
                self.assertIn("#" + ("lang=en&" if lang == "en" else "") + "question=" + key, text)

    def test_question_index_is_optional_and_does_not_rewrite_papers(self):
        def library(data):
            return json.loads(generator.render_library(data).split("=", 1)[1].strip().removesuffix(";"))

        original = dict(self.data)
        original.pop("research")
        baseline = library(original)
        current = library(self.data)
        self.assertEqual(current.pop("research"), self.research)
        self.assertEqual(current, baseline)


if __name__ == "__main__":
    unittest.main()

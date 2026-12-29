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
        self.review = self.guide["assessments"][0]

    def assert_invalid(self, item, **changes):
        original = item.copy()
        item.update(changes)
        with self.assertRaises(ValueError):
            research_map.validate(self.research, self.papers)
        item.clear()
        item.update(original)

    def test_question_ids_and_cross_guide_links(self):
        self.assertEqual(len(self.research["groups"]), 4)
        self.assertEqual([q["id"] for q in research_map.questions(self.research)],
                         [f"Q{i}" for i in range(1, 11)])
        self.entry.setdefault("secondary_questions", []).append("Q9.3")
        research_map.validate(self.research, self.papers)
        for lang in ("zh", "en"):
            pages = research_map.render(self.research, self.papers, lang, generator.github_anchor, None)
            short = self.papers[self.entry["arxiv"]]["short"]
            ref = research_map.filename("Q4", lang) + "#" + generator.github_anchor(short)
            self.assertIn(ref, pages[research_map.filename("Q9", lang)])

    def test_primary_home_and_unique_references(self):
        self.assert_invalid(self.entry, primary_question="Q5.1")
        self.assert_invalid(self.entry, secondary_questions=["Q11.1"])
        self.assert_invalid(self.entry, secondary_questions=[self.entry["primary_question"]])
        self.assert_invalid(self.entry, arxiv="9999.99999")
        self.assert_invalid(self.guide, papers=self.guide["papers"] + [self.entry])
        sub = research_map.questions(self.research)[0]["subquestions"][0]
        self.assert_invalid(sub, id="Q2.1")

    def test_translation_and_source_integrity(self):
        self.assert_invalid(self.guide, reviewed="2026-02-30")
        self.assert_invalid(self.guide, motivation_en="")
        self.assert_invalid(self.entry, method_en="中文")
        self.assert_invalid(self.entry, results_en=self.entry["results_en"] + " 99.5%")
        self.assert_invalid(self.entry, source=self.entry["source"].split("#")[0])
        self.assert_invalid(self.review, counterexample_source="https://arxiv.org/pdf/9999.99999v1#page=2")

    def test_assessments_need_relevant_evidence_and_limits(self):
        self.assert_invalid(self.review, level="L6")
        self.assert_invalid(self.review, counterexample_en="")
        self.assert_invalid(self.review, evidence=[])
        self.assert_invalid(self.review, evidence=[self.review["evidence"][0]], level="L3")
        self.assert_invalid(self.review, evidence=[self.research["guides"]["Q9"]["papers"][0]["arxiv"]])
        self.assert_invalid(self.guide, assessments=self.guide["assessments"] + [self.review])

    def test_missing_review_does_not_imply_open_or_hide_a_paper(self):
        self.guide["assessments"] = []
        for lang, pending in [("zh", "待评估"), ("en", "Unassessed")]:
            pages = research_map.render(self.research, self.papers, lang, generator.github_anchor, None)
            text = pages[research_map.filename("Q4", lang)]
            self.assertIn(pending, text)
            self.assertNotIn("**L1 ", text)
            self.assertIn(self.entry["source"], text)

    def test_both_guides_preserve_evidence_pages_and_date_order(self):
        files = generator.generate_files(self.data)
        for key, guide in self.research["guides"].items():
            papers = sorted(guide["papers"], key=lambda item: item["arxiv"])
            expected = [p["source"] for p in papers]
            expected += [r["counterexample_source"] for r in guide["assessments"] if "counterexample_source" in r]
            for lang in ("zh", "en"):
                path = generator.ROOT / "questions" / research_map.filename(key, lang)
                text = files[path]
                self.assertCountEqual(re.findall(r"https://arxiv.org/pdf/[^)]+", text), expected)
                self.assertEqual(re.findall(r"https://arxiv.org/abs/([\d.]+)", text), [p["arxiv"] for p in papers])
                self.assertIn(guide["reviewed"], text)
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

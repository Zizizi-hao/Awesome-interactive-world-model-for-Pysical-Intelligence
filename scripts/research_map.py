"""Bilingual question index and evidence guides, keyed by existing arXiv IDs."""

from collections import Counter
import datetime
import re


def load(path, load_yaml):
    research = load_yaml(path)
    guides = {}
    for key in research["guides"]:
        if not re.fullmatch(r"Q[1-9][0-9]*", key) or key in guides:
            raise ValueError(f"Invalid or duplicate guide: {key}")
        guide = load_yaml(path.with_name(key.lower() + ".yaml"))
        if guide.get("id") != key:
            raise ValueError(f"Guide ID does not match {key}")
        guides[key] = guide
    research["guides"] = guides
    return research


def questions(research):
    return [q for group in research["groups"] for q in group["questions"]]


def bilingual(item, fields, context):
    for key in fields.split():
        zh, en = item.get(key), item.get(key + "_en")
        if not (isinstance(zh, str) and zh.strip() and isinstance(en, str)
                and en.strip() and not re.search(r"[㐀-鿿]", en)):
            raise ValueError(f"Missing or invalid bilingual {key} for {context}")
        if numbers(zh) != numbers(en):
            raise ValueError(f"Mismatched numbers in {key} for {context}")


def numbers(text):
    return sorted(re.findall(r"\d+(?:\.\d+)?%?", text.replace(",", "")))


def validate(research, papers):
    """Require one bilingual research question per paper. Detailed notes are optional."""
    for group in research["groups"]:
        bilingual(group, "name", "group")
    ids = set()
    for i, q in enumerate(questions(research), 1):
        if q["id"] != f"Q{i}":
            raise ValueError(f"Invalid question ID: {q['id']}")
        ids.add(q["id"])
        bilingual(q, "name question", q["id"])

    for pid, paper in papers.items():
        if paper.get("question_id") not in ids:
            raise ValueError(f"Missing or invalid question_id for {pid}")
        bilingual(paper, "problem", pid)
        if (not re.search(r"[㐀-鿿]", paper["problem"]) or not paper["problem"].endswith("？")
                or not paper["problem_en"].endswith("?")):
            raise ValueError(f"Expected a research question in each language for {pid}")

    annotated = set()
    for key, guide in research["guides"].items():
        if key not in ids or guide["id"] != key or not guide["papers"]:
            raise ValueError(f"Unknown or empty guide: {key}")
        try:
            if datetime.date.fromisoformat(guide["reviewed"]).isoformat() != guide["reviewed"]:
                raise ValueError
        except (KeyError, TypeError, ValueError):
            raise ValueError(f"Expected quoted review date YYYY-MM-DD for {key}") from None
        bilingual(guide, "motivation progress challenges approaches", key)
        for item in guide["papers"]:
            pid = item["arxiv"]
            if pid in annotated or pid not in papers or not papers[pid].get("short"):
                raise ValueError(f"Duplicate, missing or unnamed research paper: {pid}")
            if papers[pid]["question_id"] != key:
                raise ValueError(f"Paper {pid} does not belong to guide {key}")
            annotated.add(pid)
            source = rf"https://arxiv\.org/pdf/{re.escape(pid)}v[1-9]\d*#page=[1-9]\d*"
            if not re.fullmatch(source, item.get("source", "")):
                raise ValueError(f"Expected versioned PDF and page for {pid}")
            if "limitation_source" in item:
                url = item["source"].split("#")[0]
                if not re.fullmatch(re.escape(url) + r"#page=[1-9]\d*", item["limitation_source"]):
                    raise ValueError(f"Expected a page of the same paper version for {pid}")
            bilingual(item, "method results limitations milestone", pid)


def local(item, field, lang):
    return item[field + ("_en" if lang == "en" else "")]


def filename(key, lang):
    name = key.lower() if key else "README"
    return name + (".en.md" if lang == "en" else ".md")


def title(q, lang):
    return q["id"] + " · " + local(q, "question", lang)


def publication_date(paper):
    year = str(paper["year"])
    pid = paper["links"].get("arxiv", "")
    if year == "20" + pid[:2] and re.fullmatch(r"0[1-9]|1[0-2]", pid[2:4]):
        return f"{year}-{pid[2:4]}"
    return year


def overview(research, lang, papers):
    zh = lang == "zh"
    counts = Counter(p["question_id"] for p in papers)
    index = "questions/" + filename("", lang)
    heading = "研究问题地图" if zh else "Research questions"
    intro = (f"从十大问题出发，查看 {len(papers)} 篇论文各自研究什么。"
             if zh else f"Explore the questions behind {len(papers)} papers across ten research directions.")
    lines = ["", f"## [{heading}]({index})", "", intro, ""]
    for group in research["groups"]:
        links = []
        for q in group["questions"]:
            key = q["id"]
            text = f"{key} {local(q, 'name', lang)} ({counts[key]})"
            links.append(f"[{text}](questions/{filename(key, lang)})")
        lines.append(f"- {local(group, 'name', lang)} · " + " · ".join(links))
    return lines


def render(research, papers, lang, anchor, library):
    zh = lang == "zh"
    other = "en" if zh else "zh"
    index = filename("", lang)
    heading = "研究问题地图" if zh else "Research questions"
    guides = research["guides"]
    search = "在论文库中筛选" if zh else "Filter the library"

    def opening(key, text):
        switch = "English" if zh else "简体中文"
        back = "首页" if zh else "Home"
        nav = [f"[{back}](../{index})"]
        if key:
            nav.append(f"[{heading}]({index})")
        nav.append(f"[{switch}]({filename(key, other)})")
        if library:
            fragment = ("lang=en&" if not zh else "") + "question=" + (key or "all")
            nav.append(f"[{search} ↗]({library}#{fragment})")
        return ["<!-- Generated by scripts/generate_readme.py -->", "", f"# {text}", "", " · ".join(nav), ""]

    def paper_ref(key, item):
        short = papers[item["arxiv"]]["short"]
        return f"[{short}]({filename(key, lang)}#{anchor(short)})"

    def guide_notes(key, guide):
        selected = sorted(guide["papers"], key=lambda p: p["arxiv"])
        lines = [local(guide, "motivation", lang), ""]
        progress = "目前进展" if zh else "Progress"
        lines += [f"**{progress} · {guide['reviewed']}**", "", local(guide, "progress", lang), ""]
        context = "难点与研究思路" if zh else "Challenges and approaches"
        lines += [f"<details><summary>{context}</summary>", "",
                  local(guide, "challenges", lang), "", local(guide, "approaches", lang), "", "</details>", ""]
        timeline = "进展时间轴" if zh else "Research timeline"
        lines += ["## " + timeline, "",
                  "按 arXiv 首发月份排列。点击论文名查看具体问题与实验。" if zh else
                  "Ordered by first arXiv submission. Select a paper for its question and experiments.", ""]
        for entry in selected:
            pid = entry["arxiv"]
            lines.append(f"- **{publication_date(papers[pid])}** · {paper_ref(key, entry)} · {local(entry, 'milestone', lang)}")
        lines.extend(["", "## " + ("逐篇精读" if zh else "Paper notes"), ""])
        for entry in selected:
            pid = entry["arxiv"]
            paper = papers[pid]
            source = "原文证据" if zh else "Source page"
            links = [f"[{paper['title']}](https://arxiv.org/abs/{pid})", f"[{source}]({entry['source']})"]
            if "limitation_source" in entry:
                label = "局限的实验依据" if zh else "Evidence for limitations"
                links.append(f"[{label}]({entry['limitation_source']})")
            lines += [f"### {paper['short']}", "", f"**{local(paper, 'problem', lang)}**", "", " · ".join(links), ""]
            for field, label in [("method", "方法" if zh else "Method"),
                                 ("results", "论文结果" if zh else "Reported result"),
                                 ("limitations", "局限" if zh else "Limitations")]:
                lines.append(f"- **{label}** · {local(entry, field, lang)}")
            lines.extend(["", f"[↑ {timeline}](#{anchor(timeline)})", ""])
        return lines

    pages = {}
    index_lines = opening("", heading)
    for group in research["groups"]:
        index_lines += ["## " + local(group, "name", lang), ""]
        for q in group["questions"]:
            key = q["id"]
            name = filename(key, lang)
            members = [pid for pid, paper in papers.items() if paper["question_id"] == key]
            guide = guides.get(key)
            studied = {p["arxiv"] for p in guide["papers"]} if guide else set()
            count = f"{len(members)} 篇" if zh else f"{len(members)} papers"
            index_lines.append(f"- [{title(q, lang)}]({name}) · {count}")
            lines = opening(key, title(q, lang))
            lines.extend([f"{count} · " + ("日期按 arXiv 首发月份标注。" if zh else
                         "Dates indicate the first arXiv submission."), ""])
            if guide:
                lines.extend(guide_notes(key, guide))
            remaining = sorted(set(members) - studied, reverse=True)
            if remaining:
                if guide:
                    lines += ["## " + ("更多论文与研究问题" if zh else "More papers and their questions"), ""]
                for pid in remaining:
                    paper = papers[pid]
                    label = paper.get("short") or paper["title"]
                    paper_url = f"https://arxiv.org/abs/{pid}"
                    lines.append(f"- {publication_date(paper)} · [{label}]({paper_url}) · {local(paper, 'problem', lang)}")
            pages[name] = "\n".join(lines).rstrip() + "\n"
        index_lines.append("")
    pages[index] = "\n".join(index_lines)
    return pages

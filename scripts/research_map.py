"""Bilingual question index and evidence guides, keyed by existing arXiv IDs."""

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
    """Only reviewed subquestions have a level. A paper has one primary home."""
    for group in research["groups"]:
        bilingual(group, "name", "group")
    if [level["id"] for level in research["levels"]] != [f"L{i}" for i in range(1, 6)]:
        raise ValueError("Expected maturity levels L1 through L5")
    for level in research["levels"]:
        bilingual(level, "name description", level["id"])
    parents = {}
    for i, q in enumerate(questions(research), 1):
        qid = q["id"]
        if qid != f"Q{i}" or not 4 <= len(q["subquestions"]) <= 6:
            raise ValueError(f"Invalid question order or subquestion count: {qid}")
        bilingual(q, "name question", qid)
        for j, sub in enumerate(q["subquestions"], 1):
            if sub["id"] != f"{qid}.{j}":
                raise ValueError(f"Invalid subquestion ID: {sub['id']}")
            parents[sub["id"]] = qid
            bilingual(sub, "question", sub["id"])

    annotations, sources = {}, {}
    for key, guide in research["guides"].items():
        if key not in parents.values() or guide["id"] != key or not guide["papers"]:
            raise ValueError(f"Unknown or empty guide: {key}")
        try:
            if datetime.date.fromisoformat(guide["reviewed"]).isoformat() != guide["reviewed"]:
                raise ValueError
        except (KeyError, TypeError, ValueError):
            raise ValueError(f"Expected quoted review date YYYY-MM-DD for {key}") from None
        bilingual(guide, "motivation challenges approaches", key)
        for item in guide["papers"]:
            pid = item["arxiv"]
            if pid in annotations or pid not in papers or not papers[pid].get("short"):
                raise ValueError(f"Duplicate, missing or unnamed research paper: {pid}")
            source = rf"https://arxiv\.org/pdf/{re.escape(pid)}v[1-9]\d*#page=[1-9]\d*"
            if not re.fullmatch(source, item.get("source", "")):
                raise ValueError(f"Expected versioned PDF and page for {pid}")
            primary, related = item.get("primary_question"), item.get("secondary_questions", [])
            if parents.get(primary) != key or not isinstance(related, list):
                raise ValueError(f"Invalid primary or secondary questions for {pid}")
            ids = [primary, *related]
            if len(set(ids)) != len(ids) or not set(ids) <= parents.keys():
                raise ValueError(f"Duplicate or unknown question for {pid}")
            annotations[pid] = ids
            sources[pid] = item["source"].split("#")[0]
            bilingual(item, "problem method results limitations milestone", pid)

    assessed = set()
    for key, guide in research["guides"].items():
        for review in guide["assessments"]:
            sub, level = review["question"], review["level"]
            if parents.get(sub) != key or sub in assessed or not re.fullmatch("L[1-5]", level):
                raise ValueError(f"Invalid or duplicate assessment: {sub} {level}")
            assessed.add(sub)
            evidence = review.get("evidence")
            if (not isinstance(evidence, list) or not evidence or len(set(evidence)) != len(evidence)
                    or any(sub not in annotations.get(pid, []) for pid in evidence)):
                raise ValueError(f"Missing, duplicate or unrelated evidence for {sub}")
            if level in ("L3", "L4", "L5") and len(evidence) < 2:
                raise ValueError(f"Independent evidence required for {sub} {level}")
            if "counterexample_source" in review:
                url, _, page = review["counterexample_source"].partition("#")
                if url not in {sources[pid] for pid in evidence} or not re.fullmatch(r"page=[1-9]\d*", page):
                    raise ValueError(f"Counterexample must link to a cited paper version for {sub}")
            bilingual(review, "scope rationale counterexample open_problem", sub)


def local(item, field, lang):
    return item[field + ("_en" if lang == "en" else "")]


def filename(key, lang):
    name = key.lower() if key else "README"
    return name + (".en.md" if lang == "en" else ".md")


def title(q, lang):
    return q["id"] + " · " + local(q, "question", lang)


def overview(research, lang, anchor):
    zh = lang == "zh"
    count = sum(len(g["papers"]) for g in research["guides"].values())
    index = "questions/" + filename("", lang)
    heading = "研究问题地图" if zh else "Research questions"
    intro = (f"按问题追踪进展，已精读 {count} 篇样本。等级只适用于注明的子问题和实验条件。"
             if zh else f"Follow the evidence across {count} selected papers. Ratings apply only to the stated subquestion and conditions.")
    lines = ["", f"## [{heading}]({index})", "", intro, ""]
    for group in research["groups"]:
        links = []
        for q in group["questions"]:
            key = q["id"]
            text = key + " " + local(q, "name", lang)
            if key in research["guides"]:
                links.append(f"**[{text}](questions/{filename(key, lang)})**")
            else:
                links.append(f"[{text}]({index}#{anchor(title(q, lang))})")
        lines.append(f"- {local(group, 'name', lang)} · " + " · ".join(links))
    return lines


def render(research, papers, lang, anchor, library):
    zh = lang == "zh"
    other = "en" if zh else "zh"
    index = filename("", lang)
    heading = "研究问题地图" if zh else "Research questions"
    levels = {level["id"]: local(level, "name", lang) for level in research["levels"]}
    guides = research["guides"]
    reviews = {r["question"]: r for g in guides.values() for r in g["assessments"]}
    entries = {p["arxiv"]: p for g in guides.values() for p in g["papers"]}
    subs = {s["id"]: s for q in questions(research) for s in q["subquestions"]}
    pending = "待评估" if zh else "Unassessed"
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

    def badge(sid):
        if sid not in reviews:
            return pending
        level = reviews[sid]["level"]
        return level + " " + levels[level]

    def paper_ref(pid):
        key = entries[pid]["primary_question"].split(".")[0]
        short = papers[pid]["short"]
        return f"[{short}]({filename(key, lang)}#{anchor(short)})"

    def details(item, labels):
        return [f"- **{label}** · {local(item, field, lang)}" for field, label in labels.items()]

    def guide_page(q, guide):
        key = q["id"]
        date = guide["reviewed"]
        lines = opening(key, title(q, lang))
        lines.extend([local(guide, "motivation", lang), ""])
        lines += details(guide, {"challenges": "难点" if zh else "Challenge",
                                 "approaches": "研究思路" if zh else "Approaches"})
        timeline = "进展时间轴" if zh else "Research timeline"
        lines += ["", "## " + timeline, "",
                  "按 arXiv 首发月份排列。点击论文名查看具体问题与实验。" if zh else
                  "Ordered by first arXiv submission. Select a paper for its question and experiments.", ""]
        selected = sorted(guide["papers"], key=lambda p: p["arxiv"])
        for entry in selected:
            pid = entry["arxiv"]
            lines.append(f"- **20{pid[:2]}-{pid[2:4]}** · {paper_ref(pid)} · {local(entry, 'milestone', lang)}")
        status = "子问题进展" if zh else "Progress by subquestion"
        lines += ["", f"## {status}", "", f"{date} · [{scale}]({index}#{anchor(scale)})", ""]
        for sub in q["subquestions"]:
            sid = sub["id"]
            review = reviews.get(sid)
            lines.extend(["### " + title(sub, lang), ""])
            if review:
                evidence = " · ".join(paper_ref(pid) for pid in review["evidence"])
                if "counterexample_source" in review:
                    label = "反例原文" if zh else "Counterexample source"
                    evidence += f" · [{label}]({review['counterexample_source']})"
                lines.extend([f"**{badge(sid)}** · {local(review, 'scope', lang)}", ""])
                lines += details(review, {"rationale": "依据" if zh else "Evidence",
                                          "counterexample": "反例与边界" if zh else "Limits and counterexamples",
                                          "open_problem": "待解决" if zh else "Open question"})
                lines.extend(["", evidence, ""])
            else:
                lines.extend([pending, ""])
            related = [paper_ref(pid) for pid, p in entries.items()
                       if sid in [p["primary_question"], *p.get("secondary_questions", [])]
                       and (not review or pid not in review["evidence"])]
            if related:
                lines.extend([" · ".join(["相关精读" if zh else "Related studies", *related]), ""])
        lines.extend(["## " + ("逐篇精读" if zh else "Paper notes"), ""])
        for entry in selected:
            pid = entry["arxiv"]
            paper = papers[pid]
            primary = entry["primary_question"]
            source = "原文证据" if zh else "Source page"
            lines += [f"### {paper['short']}", "",
                      f"[{paper['title']}](https://arxiv.org/abs/{pid}) · [{source}]({entry['source']})", "",
                      f"**{primary}** · {local(subs[primary], 'question', lang)}", ""]
            lines += details(entry, {"problem": "具体问题" if zh else "Problem",
                                     "method": "方法" if zh else "Method",
                                     "results": "论文结果" if zh else "Reported result",
                                     "limitations": "局限" if zh else "Limitations"})
            links = []
            for sid in entry.get("secondary_questions", []):
                parent = sid.split(".")[0]
                target = (filename(parent, lang) + "#" + anchor(title(subs[sid], lang))
                          if parent in guides else index)
                links.append(f"[{sid}]({target})")
            related = ("关联问题 " if zh else "Related ") + " · ".join(links) + " · " if links else ""
            lines.extend(["", f"{related}[↑ {timeline}](#{anchor(timeline)})", ""])
        return "\n".join(lines)

    pages = {}
    counts = len(entries), len(reviews), len(subs)
    lines = opening("", heading)
    lines += [("已精读 %d 篇，已评估 %d / %d 个子问题。等级只适用于注明的实验条件，待评估表示尚未定级。" if zh else
               "%d papers reviewed. %d of %d subquestions assessed. Ratings apply only within the stated scope. Unassessed carries no rating.") % counts, ""]
    summary = [f"**{key}** {name} × {sum(r['level'] == key for r in reviews.values())}"
               for key, name in levels.items()]
    lines.extend([" · ".join(summary), ""])
    scale = "如何读懂等级" if zh else "Interpreting the ratings"
    lines += [f"[{scale}](#{anchor(scale)}) · " + " · ".join(
        f"[{q['id']} {local(q, 'name', lang)}]({filename(q['id'], lang)})"
        for q in questions(research) if q["id"] in guides), ""]
    for group in research["groups"]:
        lines += ["## " + local(group, "name", lang), ""]
        for q in group["questions"]:
            key = q["id"]
            lines += ["### " + title(q, lang), ""]
            if key in guides:
                guide = guides[key]
                label = "进展时间轴与证据" if zh else "Timeline and evidence"
                lines += [f"**[{label}]({filename(key, lang)})** · {guide['reviewed']}", ""]
                pages[filename(key, lang)] = guide_page(q, guide)
            else:
                lines.extend([pending, ""])
            for sub in q["subquestions"]:
                sid = sub["id"]
                state = badge(sid)
                if key in guides:
                    state = f"[{state}]({filename(key, lang)}#{anchor(title(sub, lang))})"
                suffix = " · " + state if key in guides else ""
                lines.append(f"- {sid} {local(sub, 'question', lang)}{suffix}")
            lines.append("")
    lines += [f"## {scale}", "", ("等级是编者对特定实验范围内证据的判断。论文数量只反映样本覆盖，不能推算成熟度，也不能跨场景外推。" if zh else
             "Ratings are editorial judgments within stated conditions. Counts describe sample coverage only. Results may differ in other settings."), ""]
    for level in research["levels"]:
        lines.append(f"- **{level['id']} {levels[level['id']]}** · {local(level, 'description', lang)}")
    pages[index] = "\n".join(lines) + "\n"
    return pages

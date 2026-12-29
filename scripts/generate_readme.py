#!/usr/bin/env python3
"""Build the bilingual guide, full catalogues, timelines and searchable library.

Usage:
    python3 scripts/generate_readme.py
"""

import datetime
import json
import re
import sys
from pathlib import Path

if __package__:
    from .generate_timeline import render_timeline
    from . import research_map
else:
    from generate_timeline import render_timeline
    import research_map

try:
    import yaml
except ImportError:
    sys.exit("Missing dependency: pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data.yaml"
README_FILE = ROOT / "README.md"
README_FILES = {"zh": README_FILE, "en": ROOT / "README.en.md"}
CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
WAM_SURVEY = (
    '<a href="https://arxiv.org/pdf/2609.16074v1#page=1">'
    "World-Action Models for Robot Learning and Control: A Survey</a>"
)

FEATURE_ICONS = [
    ("action", "🎮", {"zh": "动作条件生成", "en": "Action-conditioned generation"}),
    ("realtime", "⚡", {"zh": "实时推理", "en": "Real-time inference"}),
    ("closedloop", "🔁", {"zh": "闭环支持", "en": "Closed-loop support"}),
    ("longhorizon", "⏳", {"zh": "长时序一致性", "en": "Long-horizon consistency"}),
]

TEXT = {
    "zh": {
        "generated": "本文件由 scripts/generate_readme.py 从 data.yaml 自动生成，请勿手动编辑",
        "switch": "**简体中文** | [English](README.en.md)",
        "stats": "📊 共收录 **{count}** 篇工作 ｜ 最后更新：{updated}",
        "overview_image": "assets/interactive-world-model1.png",
        "overview_alt": "交互式世界模型：智能体与世界模型的闭环交互",
        "chart_image": "assets/monthly-paper-counts.png",
        "chart_alt": "各类别每月收录篇数",
        "wam_alt": "从潜在世界模型、视觉语言动作模型（VLA）和视频动作模型到统一世界动作模型的时间线",
        "wam_caption": "世界动作模型（WAM）的演进",
        "wam_credit": "Lu 等（2026），{paper}，图 1",
        "legend": "交互能力图例",
        "contents": "按研究问题浏览",
        "browse": "浏览全部 {count} 篇",
        "home": "返回首页",
        "index": "| 方向导读 | 完整目录 | 入门经典 | 近期精选 |",
        "timeline": "年度代表作",
        "timeline_alt": "自动驾驶、具身智能与通用世界模型的研究时间轴",
        "timeline_note": "每年每个方向各选一篇，按 arXiv 首次提交年份排列。下方导读附论文链接。",
        "figures": "交互原理与每月收录趋势",
        "search": "在线检索论文",
        "offline": "离线检索",
        "search_text": "下载仓库后，用浏览器打开 [`docs/index.html`](docs/index.html)。支持中英文搜索，可按研究主题、年份、发表场所、能力和代码链接筛选。无需启动服务器。",
        "back": "返回研究问题",
        "questions": "| 主题 | 研究问题 | 篇数 |",
        "other": "其他论文",
        "table_header": "| 论文 | 发表 | 机构 | 交互能力 | 链接 | 研究问题与点评 |",
        "contributing": "如何贡献",
        "contribution_text": (
            "欢迎通过 Issue / PR 补充或修正条目。论文条目按分类存放在 [`data/`](data/) 目录下"
            "（入口为 [`data.yaml`](data.yaml)），请在数据文件中维护中英文点评，"
            "并运行 `python3 scripts/generate_readme.py` 同时重新生成双语主页、目录、时间轴和检索数据，"
            "字段规范见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。"
        ),
        "license": "本仓库内容采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 许可。",
        "links": {"arxiv": "论文", "project": "项目", "code": "代码", "demo": "演示"},
    },
    "en": {
        "generated": "Generated from data.yaml by scripts/generate_readme.py; do not edit manually.",
        "switch": "[简体中文](README.md) | **English**",
        "stats": "📊 **{count}** papers collected | Last updated: {updated}",
        "overview_image": "assets/interactive-world-model.en.svg",
        "overview_alt": "Interactive world models: closed-loop interaction between agents and world models",
        "chart_image": "assets/monthly-paper-counts.en.png",
        "chart_alt": "Monthly paper counts by category",
        "wam_alt": "Timeline from latent world models, vision-language-action models and video-action models to unified world-action models",
        "wam_caption": "Evolution of World-Action Models (WAMs)",
        "wam_credit": "Figure 1 from {paper} by Lu et al. (2026)",
        "legend": "Interactive capabilities",
        "contents": "Browse by research question",
        "browse": "Browse all {count} papers",
        "home": "Back to the guide",
        "index": "| Reading guide | Full catalogue | Start here | Recent pick |",
        "timeline": "Selected papers by year",
        "timeline_alt": "Timeline of selected driving, embodied AI and general world models",
        "timeline_note": "One paper per area per year, dated by first arXiv submission. The reading guides below link to each paper.",
        "figures": "How interaction works and monthly paper counts",
        "search": "Search the library",
        "offline": "Offline search",
        "search_text": "Download the repository and open [`docs/index.html`](docs/index.html#lang=en) in your browser. Select **EN** for English. Search in either language and filter by topic, year, venue, capabilities and code availability. No server required.",
        "back": "Back to research questions",
        "questions": "| Topic | Research question | Papers |",
        "other": "Other papers",
        "table_header": "| Paper | Publication | Organization | Capabilities | Links | Research question and summary |",
        "contributing": "Contributing",
        "contribution_text": (
            "Add or correct entries through Issues or pull requests. Papers are stored by category in "
            "[`data/`](data/), with [`data.yaml`](data.yaml) as the entry point. Maintain both Chinese and "
            "English summaries in the data files, then run `python3 scripts/generate_readme.py` to "
            "regenerate both guides, catalogues, timelines and search data. See [`CONTRIBUTING.en.md`](CONTRIBUTING.en.md) for the field specification."
        ),
        "license": "This repository's content is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).",
        "links": {"arxiv": "Paper", "project": "Project", "code": "Code", "demo": "Demo"},
    },
}


def localized(item: dict, key: str, language: str) -> str:
    if language == "en":
        return item.get(key + "_en") or item.get(key) or ""
    return item.get(key) or ""


def validate_data(data: dict) -> None:
    """Reject missing translations before either README is overwritten."""
    for key in ("subtitle_en", "description_en"):
        value = data["meta"].get(key)
        if not isinstance(value, str) or not value.strip() or CJK.search(value):
            raise ValueError(f"Missing or non-English meta.{key} in data.yaml")
    known = set()
    for category in data["categories"]:
        known.add(category["id"])
        value = category.get("name_en")
        if not isinstance(value, str) or not value.strip() or CJK.search(value):
            raise ValueError(f"Missing or non-English name_en for category: {category['id']}")
    for paper in data["papers"]:
        source = paper.get("_source", "data.yaml")
        context = f"{paper.get('title')} ({source})"
        if paper.get("category") not in known:
            raise ValueError(f"Unknown category '{paper.get('category')}' in paper: {context}")
        if not isinstance(paper.get("note"), str) or not paper["note"].strip():
            raise ValueError(f"Missing note for paper: {context}")
        value = paper.get("note_en")
        if not isinstance(value, str) or not value.strip() or CJK.search(value):
            raise ValueError(f"Missing or non-English note_en for paper: {context}")
        org_en = paper.get("org_en")
        if CJK.search(str(paper.get("org") or "")) and (
            not isinstance(org_en, str) or not org_en.strip()
        ):
            raise ValueError(f"Missing or non-English org_en for paper: {context}")
        if CJK.search(localized(paper, "org", "en")):
            raise ValueError(f"Missing or non-English org_en for paper: {context}")


def esc(text: str) -> str:
    return str(text).replace("|", "\\|")


def load_yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def load_data() -> dict:
    """Load data.yaml and merge the paper lists it references via `includes`."""
    data = load_yaml(DATA_FILE)
    papers = list(data.get("papers") or [])
    for rel in data.get("includes") or []:
        inc_path = ROOT / rel
        if not inc_path.is_file():
            sys.exit(f"Included data file not found: {rel}")
        inc = load_yaml(inc_path) or {}
        inc_papers = inc.get("papers") or []
        for p in inc_papers:
            p.setdefault("_source", rel)
        papers.extend(inc_papers)
    data["papers"] = papers
    for key in ("reading", "topics"):
        data[key] = load_yaml(ROOT / data[key]) if data.get(key) else []
    if data.get("research"):
        data["research"] = research_map.load(ROOT / data["research"], load_yaml)
    return data


def last_updated(meta: dict) -> str:
    """Read the date from data.yaml so local generation matches CI after the same commit.

    Do not use `git log` on data files: generating README and committing yaml in one
    commit makes CI see a newer commit date than the pre-commit generation.
    """
    explicit = meta.get("updated")
    if explicit:
        return str(explicit)
    return datetime.date.today().isoformat()


def render_links(links: dict, language: str = "zh") -> str:
    labels = TEXT[language]["links"]
    parts = []
    if links.get("arxiv"):
        parts.append(f"[{labels['arxiv']}](https://arxiv.org/abs/{links['arxiv']})")
    if links.get("project"):
        parts.append(f"[{labels['project']}]({links['project']})")
    if links.get("code"):
        parts.append(f"[{labels['code']}]({links['code']})")
    if links.get("demo"):
        parts.append(f"[{labels['demo']}]({links['demo']})")
    return " \\| ".join(parts) if parts else "—"


def render_features(features: dict) -> str:
    icons = [icon for key, icon, _ in FEATURE_ICONS if features.get(key)]
    return " ".join(icons) if icons else "—"


def render_venue(paper: dict) -> str:
    venue = paper.get("venue")
    if not venue:
        return "—"
    # 使用首次发表年月，去掉 venue 中内嵌的会议年份。
    text = re.sub(r"\s*\b(?:19|20)\d{2}\b", "", str(venue), count=1).strip()
    year = paper.get("year")
    if year:
        date_label = str(year)
        arxiv_id = str(paper.get("links", {}).get("arxiv", ""))
        match = re.fullmatch(r"([0-9]{2})(0[1-9]|1[0-2])\.[0-9]{4,5}(?:v[0-9]+)?", arxiv_id)
        if match and 2000 + int(match[1]) == year:
            date_label = f"{year}-{int(match[2])}"
        m = re.match(r"^(.*?)\s*\(([^)]+)\)\s*$", text)
        if m and m.group(1).strip():
            text = f"{m.group(1).strip()} ({date_label}, {m.group(2).strip()})"
        else:
            text = f"{text} ({date_label})"
    return esc(text)


def render_paper_row(paper: dict, language: str = "zh") -> str:
    title, short = paper["title"], paper.get("short")
    if short and title.lower().startswith(short.lower() + ":"):
        title = title[len(short) + 1:].strip()
    name = f"**{esc(short)}**: {esc(title)}" if short else f"**{esc(title)}**"
    note = esc(localized(paper, "note", language))
    if paper.get("question_id"):
        key = paper["question_id"]
        path = research_map.filename(key, language)
        problem = esc(localized(paper, "problem", language))
        note = f"**[{key}](../questions/{path}) · {problem}**<br>{note}"
    venue_year = render_venue(paper)
    org = esc(localized(paper, "org", language) or "—")
    return (
        f"| {name} | {venue_year} | {org} | "
        f"{render_features(paper.get('features', {}))} | "
        f"{render_links(paper.get('links', {}), language)} | {note} |"
    )


def github_anchor(heading: str) -> str:
    anchor = heading.lower()
    anchor = re.sub(r"[^\w\- ]", "", anchor, flags=re.UNICODE)
    return anchor.strip().replace(" ", "-")


def paper_id(paper):
    return paper.get("links", {}).get("arxiv") or paper["title"]


def validate_guide(data):
    papers = {paper_id(p): p for p in data["papers"]}
    if len(papers) != len(data["papers"]):
        raise ValueError("Duplicate paper ID")
    if data.get("research"):
        research_map.validate(data["research"], papers)
    assigned = set()
    topics = set()
    for t in data.get("topics", []):
        if not re.fullmatch("[a-z][a-z0-9-]*", t["id"]) or t["id"] in topics:
            raise ValueError(f"Invalid or duplicate topic: {t['id']}")
        topics.add(t["id"])
        for key in ("name", "question", "name_en", "question_en"):
            if not t.get(key) or (key.endswith("_en") and CJK.search(t[key])):
                raise ValueError(f"Invalid {key} for topic {t['id']}")
        for pid in t["papers"]:
            if pid in assigned or pid not in papers or papers[pid]["category"] != t["category"]:
                raise ValueError(f"Duplicate, missing or miscategorised paper in {t['id']}: {pid}")
            assigned.add(pid)
    selected, slots, picks = set(), set(), set()
    for item in data.get("reading", []):
        pid = item["id"]
        if (pid in selected or pid not in papers or not papers[pid].get("short")
                or not papers[pid].get("links", {}).get("arxiv")):
            raise ValueError(f"Duplicate, missing or unnamed reading selection: {pid}")
        selected.add(pid)
        p = papers[pid]
        for key in ("guide", "focus"):
            if key == "focus" and "focus" not in item and "focus_en" not in item:
                continue
            if not item.get(key) or not item.get(key + "_en") or CJK.search(item[key + "_en"]):
                raise ValueError(f"Invalid bilingual {key} for {pid}")
        if item.get("focus"):
            slot = (p["category"], p["year"])
            if slot in slots:
                raise ValueError(f"Duplicate timeline position: {slot}")
            slots.add(slot)
        if item.get("pick"):
            pick = (p["category"], item["pick"])
            if pick in picks or item["pick"] not in ("start", "recent"):
                raise ValueError(f"Invalid or duplicate pick: {pick}")
            picks.add(pick)


def filename(category, language):
    return category + (".en.md" if language == "en" else ".md")


def heading(category, language):
    return f"{category['name']} {category['name_en']}" if language == "zh" else category["name_en"]


def paper_link(paper):
    return f"[{esc(paper['short'])}](https://arxiv.org/abs/{paper_id(paper)})"


def render_readme(data: dict, language: str = "zh") -> str:
    validate_data(data)
    validate_guide(data)
    text = TEXT[language]
    meta = data["meta"]
    papers = {paper_id(p): p for p in data["papers"]}
    reading = data.get("reading", [])
    topics = data.get("topics", [])
    guides, browse = {}, {}
    library = meta.get("library_url")
    search_link = library + ("#lang=en" if language == "en" else "") if library else "#" + github_anchor(text["offline"])
    lines = [
        f"<!-- {text['generated']} -->", "",
        f"# {localized(meta, 'title', language)}", "",
        text["switch"], "",
        f"> {localized(meta, 'subtitle', language)}", "",
        text["stats"].format(count=len(papers), updated=last_updated(meta))
        + f" · **[{text['search']} ↗]({search_link})**", "",
        text["index"], "| :--- | :--- | :--- | :--- |",
    ]
    for c in data["categories"]:
        cid = c["id"]
        guides[cid] = [(papers[g["id"]], g) for g in reading if papers[g["id"]]["category"] == cid]
        picks = {g["pick"]: paper_link(p) for p, g in guides[cid] if g.get("pick")}
        count = sum(p["category"] == cid for p in papers.values())
        browse[cid] = f"[{text['browse'].format(count=count)}](papers/{filename(cid, language)})"
        anchor = github_anchor(heading(c, language))
        lines.append(f"| [{localized(c, 'name', language)}](#{anchor}) | {browse[cid]} | "
                     f"{picks.get('start', '—')} | {picks.get('recent', '—')} |")
    if data.get("research"):
        lines.extend(research_map.overview(data["research"], language, data["papers"]))
    if any(g.get("focus") for g in reading):
        timeline = "timeline.en.svg" if language == "en" else "timeline.svg"
        lines += [
            "", f"## {text['timeline']}", "",
            f"![{text['timeline_alt']}](docs/{timeline})", "", text["timeline_note"],
        ]
    lines += [
        "", f"<details><summary>{text['figures']}</summary>", "",
        localized(meta, "description", language).strip(), "",
        '<p align="center">',
        f'  <img src="{text["overview_image"]}" alt="{text["overview_alt"]}" width="760">',
        "</p>", "", '<p align="center">',
        f'  <img src="{text["chart_image"]}" alt="{text["chart_alt"]}" width="760">',
        "</p>", "", "</details>",
    ]
    for c in data["categories"]:
        cid = c["id"]
        lines += ["", f"## {heading(c, language)}", ""]
        if cid == "embodied":
            lines += [
                '<p align="center">',
                '  <a href="assets/wam-survey.png">',
                f'    <img src="assets/wam-survey.png" alt="{text["wam_alt"]}" width="100%">',
                "  </a><br>",
                f"  <strong>{text['wam_caption']}</strong><br>",
                f"  <sub>{text['wam_credit'].format(paper=WAM_SURVEY)}</sub>",
                "</p>", "",
            ]
        for p, item in guides[cid]:
            lines.append(f"- **{paper_link(p)}** ({p['year']}) · {localized(item, 'guide', language)}")
        links = [
            f"[{localized(t, 'name', language)}](papers/{filename(cid, language)}#{github_anchor(localized(t, 'name', language))})"
            for t in topics if t["category"] == cid
        ]
        lines += ["", " · ".join([f"**{browse[cid]}**", *links])]
    lines += [
        "", f"## {text['offline']}", "", text["search_text"], "",
        f"## {text['contributing']}", "", text["contribution_text"], "",
        "## License", "", text["license"], "",
    ]
    return "\n".join(lines)


def render_catalogue(data, category, language):
    text = TEXT[language]
    cid = category["id"]
    other = "en" if language == "zh" else "zh"
    papers = {paper_id(p): p for p in data["papers"] if p["category"] == cid}
    topics = [t for t in data.get("topics", []) if t["category"] == cid]
    remaining = papers.keys() - {pid for t in topics for pid in t["papers"]}
    if remaining:
        # New papers remain accessible before editorial topic assignment.
        topics.append({"name": text["other"], "papers": sorted(remaining)})
    lines = [
        f"<!-- {text['generated']} -->", "", f"# {heading(category, language)}", "",
        f"[{text['home']}](../{README_FILES[language].name}) · "
        f"[{'English' if language == 'zh' else '简体中文'}]({filename(cid, other)})", "",
        text["stats"].format(count=len(papers), updated=last_updated(data["meta"])), "",
        f"## {text['contents']}", "", text["questions"], "| :--- | :--- | ---: |",
    ]
    for t in topics:
        name = localized(t, "name", language)
        lines.append(f"| [{name}](#{github_anchor(name)}) | {localized(t, 'question', language)} | {len(t['papers'])} |")
    labels = " · ".join(f"{icon} {label[language]}" for _, icon, label in FEATURE_ICONS)
    lines += ["", f"**{text['legend']}**  {labels}"]
    for t in topics:
        lines += ["", f"## {localized(t, 'name', language)}", "", text["table_header"],
                  "| :--- | :--- | :--- | :---: | :--- | :--- |"]
        group = sorted((papers[k] for k in t["papers"]), key=lambda p: (p["year"], paper_id(p)), reverse=True)
        lines.extend(render_paper_row(p, language) for p in group)
        lines += ["", f"[↑ {text['back']}](#{github_anchor(text['contents'])})"]
    return "\n".join(lines) + "\n"


def render_library(data):
    """Keep data local so the site also works when opened from disk."""
    topics = data.get("topics", [])
    topic_by_id = {pid: t["id"] for t in topics for pid in t["papers"]}
    metadata = {
        "updated": last_updated(data["meta"]),
        "categories": data["categories"],
        "topics": [{k: v for k, v in t.items() if k != "papers"} for t in topics],
        "reading": data.get("reading", []),
    }
    if data.get("research"):
        metadata["research"] = data["research"]
    rows = []
    for p in data["papers"]:
        record = {k: v for k, v in p.items() if not k.startswith("_")}
        record.setdefault("links", {})
        record["topic"] = topic_by_id.get(paper_id(p), "")
        record["publication"] = render_venue(p)
        rows.append(json.dumps(record, ensure_ascii=False, separators=(",", ":")))
    header = json.dumps(metadata, ensure_ascii=False, separators=(",", ":"))
    return "window.LIBRARY=" + header[:-1] + ',"papers":[\n' + ",\n".join(rows) + "\n]};\n"


def generate_files(data):
    # Render everything before writing, so a bad translation cannot cause a partial update.
    files = {path: render_readme(data, lang) for lang, path in README_FILES.items()}
    for lang in README_FILES:
        for c in data["categories"]:
            files[ROOT / "papers" / filename(c["id"], lang)] = render_catalogue(data, c, lang)
        timeline = "timeline.en.svg" if lang == "en" else "timeline.svg"
        files[ROOT / "docs" / timeline] = render_timeline(data, lang)
        if data.get("research"):
            papers = {paper_id(p): p for p in data["papers"]}
            pages = research_map.render(data["research"], papers, lang, github_anchor,
                                        data["meta"].get("library_url"))
            files.update({ROOT / "questions" / name: content for name, content in pages.items()})
    files[ROOT / "docs" / "library.js"] = render_library(data)
    return files


def main():
    try:
        files = generate_files(load_data())
    except ValueError as error:
        sys.exit(str(error))
    for path, content in files.items():
        path.parent.mkdir(exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"Generated {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

"use strict";

// Loaded after the local catalogue. UI helpers and the active filters live in app.js.
const research = window.LIBRARY.research || { groups: [], guides: {} };
const questions = research.groups.flatMap(group => group.questions);
const questionById = new Map(questions.map(q => [q.id, q]));
const questionCounts = new Map();
for (const p of window.LIBRARY.papers) {
  questionCounts.set(p.question_id, (questionCounts.get(p.question_id) || 0) + 1);
}
const studies = new Map(Object.values(research.guides).flatMap(g => g.papers.map(p => [p.arxiv, p])));
const reviewedPapers = new Map(window.LIBRARY.papers.filter(p => studies.has(p.links.arxiv))
  .map(p => [p.links.arxiv, p]));

function questionFromHash(value) {
  // Older shared links may include a numeric suffix. Open the parent guide.
  const id = (value || "").replace(/\.\d+$/, "");
  if (questionById.has(id)) return id;
  return id === "all" && questions.length ? "all" : "";
}

function tr(zh, en) {
  return lang === "zh" ? zh : en;
}

function describe(item, fields) {
  const body = node("div", "", "explanation");
  for (const [key, zh, en] of fields) {
    const p = node("p");
    p.append(node("strong", tr(zh, en) + " "), local(item, key));
    body.append(p);
  }
  return body;
}

function paperQuestion(p) {
  const q = questionById.get(p.question_id);
  const line = node("p", "", "paper-problem");
  if (q && question !== q.id) {
    const b = button(q.id + " " + local(q, "name"), () => chooseQuestion(q.id));
    b.title = local(q, "question");
    line.append(b);
  }
  line.append(local(p, "problem"));
  return line;
}

function studyNotes(study, expanded = false) {
  const details = node("details", "", "study");
  details.open = expanded;
  const paper = reviewedPapers.get(study.arxiv);
  details.append(node("summary", expanded ? local(paper, "problem") :
    tr("精读 · 方法、结果与局限", "Paper notes · Method, results and limitations")));
  details.append(describe(study, [
    ["method", "方法", "Method"], ["results", "论文结果", "Reported result"],
    ["limitations", "局限", "Limitations"]
  ]));
  const links = node("div", "", "study-links");
  links.append(link(tr("原文证据 ↗", "Source page ↗"), study.source));
  if (study.limitation_source) {
    links.append(link(tr("局限的实验依据 ↗", "Evidence for limitations ↗"), study.limitation_source));
  }
  details.append(links);
  return details;
}

function chooseQuestion(id) {
  question = id;
  if (timeline) {
    timeline = false;
    reset();
  } else {
    refresh();
  }
  $("map").querySelector("h2").focus({ preventScroll: true });
  $("map").scrollIntoView({ block: "start" });
}

function researchIndex(panel) {
  const grid = node("div", "", "map-grid");
  for (const group of research.groups) {
    const section = node("div");
    section.append(node("h3", local(group, "name")));
    for (const q of group.questions) {
      const guide = research.guides[q.id];
      const b = button("", () => chooseQuestion(q.id), guide ? "reviewed" : "");
      const count = questionCounts.get(q.id) || 0;
      const notes = guide ? tr(" · 含精读", " · With notes") : "";
      b.append(node("strong", q.id), node("span", local(q, "question")),
        node("small", t.count(count) + notes + " →"));
      section.append(b);
    }
    grid.append(section);
  }
  panel.append(grid);
}

function progressTimeline(guide) {
  const section = node("div", "", "progress");
  const row = node("div", "", "events");
  const note = node("div");
  for (const study of [...guide.papers].sort((a, b) => a.arxiv.localeCompare(b.arxiv))) {
    const id = study.arxiv;
    const b = button("", () => {
      const open = b.getAttribute("aria-expanded") === "false";
      for (const peer of row.children) peer.setAttribute("aria-expanded", peer === b && open);
      note.replaceChildren();
      if (open) note.append(studyNotes(study, true));
    });
    b.setAttribute("aria-expanded", "false");
    b.append(node("time", "20" + id.slice(0, 2) + "-" + id.slice(2, 4)),
      node("strong", reviewedPapers.get(id).short), node("span", local(study, "milestone")));
    row.append(b);
  }
  section.append(row, note);
  return section;
}

function researchDetail(panel, q) {
  const guide = research.guides[q.id];
  const nav = node("div", "", "map-nav");
  nav.append(button(tr("← 全部问题", "← All questions"), () => chooseQuestion("all")));
  const picker = node("select");
  picker.setAttribute("aria-label", tr("切换研究问题", "Switch question"));
  for (const item of questions) {
    picker.add(new Option(item.id + " " + local(item, "name"), item.id));
  }
  picker.value = q.id;
  picker.onchange = () => chooseQuestion(picker.value);
  nav.append(picker);
  panel.prepend(nav);
  if (!guide) return;
  const intro = node("details");
  intro.append(node("summary", tr("背景与研究思路", "Background and approaches")),
    describe(guide, [["motivation", "动机", "Motivation"], ["challenges", "难点", "Challenge"],
      ["approaches", "研究思路", "Approaches"]]));
  const progress = node("p");
  progress.append(node("strong", tr("目前进展", "Progress") + " · " + guide.reviewed + "  "), local(guide, "progress"));
  panel.append(progress, intro, progressTimeline(guide));
}

function renderResearch() {
  const panel = $("map");
  $("research").hidden = !questions.length;
  panel.hidden = !question;
  if (!question || panel.dataset.view === lang + question) return;
  panel.dataset.view = lang + question;
  const q = questionById.get(question);
  const title = node("h2", q ? q.id + " · " + local(q, "question") : tr("研究问题地图", "Research questions"));
  title.tabIndex = -1;
  panel.replaceChildren(title);
  if (q) {
    researchDetail(panel, q);
  } else {
    panel.append(node("p", tr(
      "选择一个大问题，查看每篇论文的具体提问。" + studies.size + " 篇精读另附时间轴和实验证据。",
      "Choose a research question to see what each paper investigates. Timelines and experimental evidence are available for " + studies.size + " selected papers.")));
    researchIndex(panel);
  }
}

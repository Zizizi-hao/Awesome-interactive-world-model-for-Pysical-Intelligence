"use strict";

// Loaded after the local catalogue. UI helpers and the active filters live in app.js.
const research = window.LIBRARY.research || { groups: [], levels: [], guides: {} };
const questions = research.groups.flatMap(group => group.questions);
const subquestions = questions.flatMap(q => q.subquestions);
const guides = Object.values(research.guides);
const studies = new Map(guides.flatMap(g => g.papers).map(p => [p.arxiv, p]));
const assessments = new Map(guides.flatMap(g => g.assessments).map(r => [r.question, r]));
const studyNames = new Map(window.LIBRARY.papers.filter(p => studies.has(p.links.arxiv))
  .map(p => [p.links.arxiv, p.short]));

function isQuestion(id) {
  return id === "all" || questions.some(q => q.id === id) || subquestions.some(s => s.id === id);
}

function matchesQuestion(study, id) {
  return study && (id === "all" || [study.primary_question, ...(study.secondary_questions || [])]
    .some(s => s === id || s.startsWith(id + ".")));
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

function studyNotes(study) {
  const details = node("details", "", "study");
  details.append(node("summary", study.primary_question + " · " + local(study, "problem")));
  details.append(describe(study, [
    ["method", "方法", "Method"], ["results", "论文结果", "Reported result"],
    ["limitations", "局限", "Limitations"]
  ]));
  const links = node("div", "", "study-links");
  links.append(link(tr("原文证据 ↗", "Source page ↗"), study.source));
  for (const id of [study.primary_question, ...(study.secondary_questions || [])]) {
    const sub = subquestions.find(s => s.id === id);
    const b = button(id, () => {
      if (timeline) { timeline = false; reset(); }
      chooseQuestion(id);
    });
    b.title = local(sub, "question");
    links.append(b);
  }
  details.append(links);
  return details;
}

function chooseQuestion(id) {
  question = id;
  refresh();
  const target = id.includes(".") ? $("map").querySelector(".review") : $("map").querySelector("h2");
  target.focus({ preventScroll: true });
  if (id.includes(".")) target.scrollIntoView({ block: "nearest" });
  else $("map").scrollIntoView({ block: "start" });
}

function levelName(review) {
  if (!review) return tr("待评估", "Unassessed");
  return review.level + " " + local(research.levels.find(l => l.id === review.level), "name");
}

function researchIndex(panel) {
  const counts = node("div", "", "level-counts");
  for (const level of research.levels) {
    const n = [...assessments.values()].filter(item => item.level === level.id).length;
    const stat = node("span", level.id + " " + local(level, "name") + "  ");
    stat.append(node("strong", String(n)));
    counts.append(stat);
  }
  panel.append(counts);
  const grid = node("div", "", "map-grid");
  for (const group of research.groups) {
    const section = node("div");
    section.append(node("h3", local(group, "name")));
    for (const q of group.questions) {
      const guide = research.guides[q.id];
      const b = button("", () => chooseQuestion(q.id), guide ? "reviewed" : "");
      b.append(node("strong", q.id), node("span", local(q, "question")));
      if (guide) b.append(node("small", tr("查看进展 →", "See progress →")));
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
      if (open) {
        const details = studyNotes(study);
        details.open = true;
        note.append(details);
      }
    });
    b.setAttribute("aria-expanded", "false");
    b.append(node("time", "20" + id.slice(0, 2) + "-" + id.slice(2, 4)),
      node("strong", studyNames.get(id)), node("span", local(study, "milestone")));
    row.append(b);
  }
  section.append(row, note);
  return section;
}

function researchDetail(panel, q) {
  const guide = research.guides[q.id];
  const nav = node("div", "", "map-nav");
  nav.append(button(tr("← 全部问题", "← All questions"), () => chooseQuestion("all")));
  for (const item of questions.filter(item => research.guides[item.id])) {
    const b = button(item.id + " " + local(item, "name"), () => chooseQuestion(item.id));
    b.setAttribute("aria-pressed", item.id === q.id);
    nav.append(b);
  }
  panel.prepend(nav);
  if (guide) {
    const intro = node("details", "", "context");
    intro.append(node("summary", tr("难点与研究思路", "Challenges and approaches")),
      describe(guide, [["challenges", "难点", "Challenge"], ["approaches", "研究思路", "Approaches"]]));
    panel.append(node("p", local(guide, "motivation")), intro, progressTimeline(guide));
  }
  const progress = node("div", "", "sub-grid");
  const list = node("div", "", "sub-list");
  for (const sub of q.subquestions) {
    const b = button("", () => chooseQuestion(sub.id === question ? q.id : sub.id));
    b.setAttribute("aria-pressed", question === sub.id);
    b.append(node("span", sub.id + "  " + local(sub, "question")), node("small", levelName(assessments.get(sub.id))));
    list.append(b);
  }
  // Show a review on first visit without filtering the list until a subquestion is selected.
  const active = question === q.id ? q.subquestions.find(s => assessments.has(s.id))
    : q.subquestions.find(s => s.id === question);
  const review = active && assessments.get(active.id);
  const body = node("div", "", "review");
  body.tabIndex = -1;
  if (review) {
    body.append(node("strong", active.id + " · " + levelName(review) + "  /  " + guide.reviewed),
      describe(review, [["scope", "适用范围", "Scope"], ["rationale", "依据", "Evidence"],
        ["counterexample", "反例与边界", "Limits"], ["open_problem", "待解决", "Open question"]]));
    const refs = node("div", "", "study-links");
    for (const pid of review.evidence) refs.append(link(studyNames.get(pid) + " ↗", studies.get(pid).source));
    if (review.counterexample_source) {
      refs.append(link(tr("反例原文 ↗", "Counterexample source ↗"), review.counterexample_source));
    }
    body.append(refs);
  } else {
    body.append(node("strong", (active || q).id + " · " + levelName()),
      node("p", tr("此处尚未完成证据评审，当前样本无法判断研究进度。",
        "The evidence review is incomplete. This sample cannot establish progress yet.")));
  }
  if (question !== q.id) body.append(button(tr("查看全部子问题", "Clear subquestion"), () => chooseQuestion(q.id)));
  progress.append(list, body);
  panel.append(progress);
}

function renderResearch() {
  const panel = $("map");
  $("research").hidden = !questions.length;
  panel.hidden = !question;
  const hasResults = !question || [...studies.values()].some(s => matchesQuestion(s, question));
  $("categories").hidden = document.querySelector(".layout").hidden = !hasResults;
  $("query").disabled = !hasResults;
  $("query").placeholder = hasResults ? t.search : tr("此问题暂无精读论文", "No reviewed papers for this question yet");
  if (!question || panel.dataset.view === lang + question) return;
  panel.dataset.view = lang + question;
  const q = questions.find(item => item.id === question.split(".")[0]);
  const title = node("h2", q ? q.id + " · " + local(q, "question") : tr("研究问题地图", "Research questions"));
  title.tabIndex = -1;
  panel.replaceChildren(title);
  if (q) {
    researchDetail(panel, q);
  } else {
    panel.append(node("p", tr(
      "已精读 " + studies.size + " 篇，已评估 " + assessments.size + " / " + subquestions.length + " 个子问题。选择问题查看时间轴、实验证据与局限。",
      studies.size + " papers reviewed · " + assessments.size + " of " + subquestions.length + " subquestions assessed. Choose a question for its timeline, evidence and limits.")));
    researchIndex(panel);
  }
  const scale = node("details", "", "scale");
  scale.append(node("summary", tr("如何读懂等级", "Interpreting the ratings")));
  scale.append(node("p", tr("等级只适用于注明的实验条件。待评估表示尚未定级。", "Ratings apply within the stated scope. Unassessed carries no rating.")));
  for (const level of research.levels) scale.append(node("p", level.id + " " + local(level, "name") + " · " + local(level, "description")));
  panel.append(scale);
  if (hasResults) panel.append(node("p", tr("下方可筛选主问题及关联问题的精读论文。", "Filter the reviewed papers below, including related studies."), "sample-note"));
}

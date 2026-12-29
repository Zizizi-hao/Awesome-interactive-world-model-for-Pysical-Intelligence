"use strict";

const $ = id => document.getElementById(id);
const { papers, topics, categories, reading, updated } = window.LIBRARY;
const featured = new Map(reading.map(g => [g.id, g]));
const subjects = new Map(topics.map(t => [t.id, t]));
const areas = new Map(categories.map(c => [c.id, c]));
const capabilities = ["action", "realtime", "closedloop", "longhorizon"];
const checkboxes = [...capabilities, "code", "picks"];
const pageSize = 12;

const copy = {
  zh: {
    title: "交互世界模型论文库", library: "论文库", research: "问题地图", timeline: "年度代表作",
    timelineNote: "每年每个方向各选一篇，按 arXiv 首次提交年份排列。下方可在时间轴选文中检索。",
    search: "搜索论文、机构、关键词或 arXiv 编号", all: "全部方向", filters: "筛选", reset: "清空筛选",
    topic: "研究主题", year: "首发年份", venue: "发表场所", any: "全部", features: "交互能力",
    action: "动作条件生成", realtime: "实时推理", closedloop: "闭环支持", longhorizon: "长时序一致性",
    hasCode: "提供代码链接", picks: "只看精选", pick: "精选", paper: "论文", project: "项目", code: "代码", demo: "演示",
    sort: "排序", newest: "最新发布", oldest: "最早发布", titleSort: "标题 A–Z", selected: "精选优先",
    empty: "没有符合条件的论文", prev: "上一页", next: "下一页", open: "展开筛选", close: "收起筛选",
    stats: `${papers.length} 篇论文　/　${topics.length} 个研究主题　/　更新于 ${updated}`,
    count: n => `${n} 篇论文`
  },
  en: {
    title: "Interactive World Models", library: "Library", research: "Questions", timeline: "Timeline",
    timelineNote: "One selection per area and year, dated by first arXiv submission. Search within the timeline below.",
    search: "Search papers, labs or arXiv IDs", all: "All areas", filters: "Filters", reset: "Clear filters",
    topic: "Research topic", year: "First published", venue: "Venue", any: "All", features: "Capabilities",
    action: "Action-conditioned", realtime: "Real-time", closedloop: "Closed-loop", longhorizon: "Long horizon",
    hasCode: "Has code link", picks: "Featured only", pick: "Featured", paper: "Paper", project: "Project", code: "Code", demo: "Demo",
    sort: "Sort by", newest: "Newest first", oldest: "Oldest first", titleSort: "Title A–Z", selected: "Featured first",
    empty: "No papers match these filters", prev: "Previous", next: "Next", open: "Show filters", close: "Hide filters",
    stats: `${papers.length} papers　/　${topics.length} topics　/　Updated ${updated}`,
    count: n => n === 1 ? "1 paper" : `${n} papers`
  }
};

const initial = new URLSearchParams(location.hash.slice(1));
let lang = initial.get("lang") === "en" ? "en" : "zh";
let timeline = initial.has("timeline");
let question = timeline ? "" : questionFromHash(initial.get("question"));
let area = areas.has(initial.get("area")) ? initial.get("area") : "";
let page = Number(initial.get("page")) || 1;
let t = copy[lang];

function local(item, key) {
  return (lang === "en" && item[key + "_en"]) || item[key] || "";
}

function node(tag, text, className) {
  const el = document.createElement(tag);
  if (text) el.textContent = text;
  if (className) el.className = className;
  return el;
}

function button(text, onClick, className) {
  const b = node("button", text, className);
  b.type = "button";
  b.onclick = onClick;
  return b;
}

function link(text, href) {
  const a = node("a", text);
  a.href = href;
  a.target = "_blank";
  a.rel = "noopener";
  return a;
}

function options(id, choices, selected) {
  const el = $(id);
  el.replaceChildren();
  for (const [value, label] of choices) el.add(new Option(label, value));
  if (choices.some(([key]) => key === selected)) el.value = selected;
}

function topicOptions(selected) {
  const select = $("topic");
  select.replaceChildren(new Option(t.any, ""));
  for (const c of categories.filter(c => !area || c.id === area)) {
    const group = node("optgroup");
    group.label = local(c, "name");
    for (const item of topics.filter(i => i.category === c.id)) {
      const option = new Option(local(item, "name"), item.id);
      option.selected = selected === item.id;
      group.append(option);
    }
    select.append(group);
  }
}

// An entry's year is the first publication year, independent of the conference edition.
function venue(p) {
  return (p.venue || "").replace(/\b(?:19|20)\d{2}\b/g, "").replace(/\s*\([^)]*\)\s*$/, "").trim();
}

function normalize(s) {
  return s.normalize("NFKC").toLowerCase().replace(/[‐‑–—-]/g, "");
}

function searchTerms(query) {
  const text = query.replace(/(?:https?:\/\/(?:www\.)?arxiv\.org\/(?:abs|pdf|html)\/|arxiv:\s*)?(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?/gi, "$1");
  return normalize(text).trim().split(/\s+/);
}

const index = new Map(papers.map(p => {
  const topic = subjects.get(p.topic) || {};
  const q = questionById.get(p.question_id) || {};
  const c = areas.get(p.category);
  return [p, normalize([p.title, p.short, p.org, p.org_en, p.note, p.note_en, p.venue, p.year,
    p.problem, p.problem_en, q.name, q.name_en, q.question, q.question_en,
    p.links.arxiv, topic.name, topic.name_en, c.name, c.name_en, ...(p.tags || []),
    ...Object.values(studies.get(p.links.arxiv) || {})].join(" "))];
}));

function buildControls(first = false) {
  t = copy[lang];
  document.documentElement.lang = lang === "zh" ? "zh-CN" : "en";
  document.title = t.title;
  document.querySelectorAll("[data-text]").forEach(el => el.textContent = t[el.dataset.text]);
  $("stats").textContent = t.stats;
  $("language").textContent = lang === "en" ? "中文" : "EN";
  $("query").placeholder = t.search;
  $("query").setAttribute("aria-label", t.search);
  $("sort").setAttribute("aria-label", t.sort);
  $("toggle").textContent = $("toggle").getAttribute("aria-expanded") === "true" ? t.close : t.open;
  const value = id => first ? initial.get(id) : $(id).value;
  options("year", [["", t.any], ...[...new Set(papers.map(p => p.year))].sort().reverse().map(y => [String(y), y])], value("year"));
  options("venue", [["", t.any], ...[...new Set(papers.map(venue).filter(Boolean))].sort().map(v => [v, v])], value("venue"));
  options("sort", ["newest", "oldest", "selected", "titleSort"].map(key => [key, t[key]]), value("sort"));
  topicOptions(value("topic"));
  if (first) {
    $("query").value = initial.get("query") || "";
    for (const id of checkboxes) $(id).checked = initial.has(id);
  }
  $("timeline").src = lang === "zh" ? "timeline.svg" : "timeline.en.svg";
  $("timeline").alt = t.timeline;
}

function saveView() {
  const params = new URLSearchParams();
  if (lang !== "zh") params.set("lang", lang);
  if (timeline) params.set("timeline", "1");
  if (question) params.set("question", question);
  if (area) params.set("area", area);
  for (const id of ["query", "topic", "year", "venue", "sort"]) {
    if ($(id).value && !(id === "sort" && $(id).value === "newest")) params.set(id, $(id).value);
  }
  for (const id of checkboxes) if ($(id).checked) params.set(id, "1");
  if (page > 1) params.set("page", page);
  history.replaceState(null, "", params.size ? "#" + params : location.href.split("#")[0]);
}

function renderCard(p) {
  const article = node("article", "", p.category);
  const pick = featured.get(p.links.arxiv);
  const info = node("div", "", "info");
  info.append(node("span", local(areas.get(p.category), "name"), "area"), node("span", p.publication));
  if (pick) info.append(node("span", "★ " + t.pick, "star"));
  const heading = node("h3");
  const name = p.short && !p.title.toLowerCase().startsWith(p.short.toLowerCase()) ? p.short + " · " + p.title : p.title;
  const url = p.links.arxiv ? "https://arxiv.org/abs/" + p.links.arxiv : p.links.project;
  heading.append(url ? link(name, url) : name);
  article.append(info, heading);
  if (p.org) article.append(node("div", local(p, "org"), "org"));
  if (timeline && pick) article.append(node("p", local(pick, "guide"), "lead"));
  if (p.problem) article.append(paperQuestion(p));
  article.append(node("p", local(p, "note")));
  const study = studies.get(p.links.arxiv);
  if (study) article.append(studyNotes(study));
  const bottom = node("div", "", "bottom");
  const labels = node("div", "", "tags");
  if (p.topic) labels.append(node("span", local(subjects.get(p.topic), "name")));
  for (const key of capabilities) if (p.features?.[key]) labels.append(node("span", t[key]));
  const links = node("div", "", "links");
  if (p.links.arxiv) links.append(link(t.paper + " ↗", url));
  for (const key of ["project", "code", "demo"]) {
    if (p.links[key]) links.append(link(t[key] + " ↗", p.links[key]));
  }
  bottom.append(labels, links);
  article.append(bottom);
  return article;
}

const newestFirst = (a, b) => b.year - a.year || (b.links.arxiv || "").localeCompare(a.links.arxiv || "");
const order = {
  newest: newestFirst,
  oldest: (a, b) => -newestFirst(a, b),
  titleSort: (a, b) => a.title.localeCompare(b.title, "en"),
  selected: (a, b) => Number(featured.has(b.links.arxiv)) - Number(featured.has(a.links.arxiv)) || newestFirst(a, b)
};

function render() {
  $("history").hidden = !timeline;
  $("library").setAttribute("aria-pressed", !timeline && !question);
  $("research").setAttribute("aria-pressed", Boolean(question));
  $("milestones").setAttribute("aria-pressed", timeline);
  renderResearch();
  const terms = searchTerms($("query").value);
  const checks = capabilities.filter(key => $(key).checked);
  const chosen = $("topic").value;
  const year = $("year").value;
  const publication = $("venue").value;
  const matches = papers.filter(p =>
    (!timeline || featured.get(p.links.arxiv)?.focus) &&
    (!question || question === "all" || p.question_id === question) &&
    (!year || String(p.year) === year) &&
    (!publication || venue(p) === publication) &&
    (!$("code").checked || p.links.code) &&
    (!$("picks").checked || featured.has(p.links.arxiv)) &&
    checks.every(key => p.features?.[key]) &&
    terms.every(word => questionById.has(word.toUpperCase())
      ? p.question_id === word.toUpperCase() : index.get(p).includes(word))
  );

  $("categories").replaceChildren();
  for (const cat of [{ id: "" }, ...categories]) {
    const count = matches.filter(p => !cat.id || p.category === cat.id).length;
    const b = button(cat.id ? local(cat, "name") : t.all, () => {
      area = cat.id;
      topicOptions("");
      refresh();
      $("categories").querySelector('[aria-pressed="true"]').focus({ preventScroll: true });
    }, cat.id);
    b.append(node("span", String(count)));
    b.setAttribute("aria-pressed", cat.id === area);
    $("categories").append(b);
  }
  const results = matches.filter(p => (!area || area === p.category) && (!chosen || p.topic === chosen))
    .sort(order[$("sort").value]);
  const pages = Math.max(1, Math.ceil(results.length / pageSize));
  page = Math.min(Math.max(1, Math.floor(page)), pages);
  $("count").textContent = t.count(results.length);
  $("question").hidden = !chosen || Boolean(question);
  $("question").textContent = chosen ? local(subjects.get(chosen), "question") : "";
  $("empty").hidden = results.length > 0;
  $("papers").replaceChildren(...results.slice((page - 1) * pageSize, page * pageSize).map(renderCard));
  $("pages").replaceChildren();
  if (pages > 1) {
    const changePage = delta => {
      page += delta;
      render();
      $("count").focus({ preventScroll: true });
      $("categories").scrollIntoView();
    };
    const prev = button("← " + t.prev, () => changePage(-1));
    const next = button(t.next + " →", () => changePage(1));
    prev.disabled = page === 1;
    next.disabled = page === pages;
    $("pages").append(prev, node("span", page + " / " + pages), next);
  }
  saveView();
}

function refresh() {
  page = 1;
  render();
}

function reset() {
  $("query").value = "";
  for (const key of checkboxes) $(key).checked = false;
  for (const id of ["year", "venue"]) $(id).value = "";
  $("sort").value = timeline ? "oldest" : "newest";
  area = "";
  topicOptions("");
  refresh();
}

$("filters").onchange = refresh;
$("query").oninput = refresh;
$("sort").onchange = refresh;
$("clear").onclick = $("reset").onclick = reset;
$("library").onclick = () => { question = ""; timeline = false; reset(); };
$("research").onclick = () => { question = "all"; timeline = false; reset(); };
$("milestones").onclick = () => { question = ""; timeline = true; reset(); };
$("language").onclick = () => { lang = lang === "zh" ? "en" : "zh"; buildControls(); render(); };
$("toggle").onclick = () => {
  const open = $("filters").classList.toggle("open");
  $("toggle").setAttribute("aria-expanded", open);
  $("toggle").textContent = open ? t.close : t.open;
};
document.addEventListener("keydown", event => {
  if (event.key === "/" && !event.ctrlKey && !event.metaKey && !event.altKey && !event.target.matches("input,select")) {
    event.preventDefault();
    $("query").focus();
  }
});

// Small decorative terrain, drawn locally. The orange curve follows the same surface.
function landscape() {
  const point = (x, z) => {
    const h = 100 * Math.exp(-(((x - 400) / 92) ** 2 + ((z - 0.42) / 0.32) ** 2))
      + 65 * Math.exp(-(((x - 180) / 100) ** 2 + ((z - 0.65) / 0.25) ** 2))
      + 18 * Math.cos(x / 60 + z * 7);
    return [x + z * 95, 118 + z * 118 - h].map(Math.round).join(",");
  };
  const curve = z => point(310 + 140 * Math.sin(z * 6 + 0.3), z);
  const path = (n, fn) => "M" + Array.from({ length: n + 1 }, (_, i) => fn(i / n)).join(" ");
  const rows = Array.from({ length: 27 }, (_, i) => path(88, x => point(x * 700 - 60, i / 26)));
  const cols = Array.from({ length: 53 }, (_, i) => path(30, z => point(i * 14 - 50, z)));
  $("landscape").innerHTML = `<g fill="none" stroke="#277e7a" stroke-width=".8">
    <path d="${cols.join("")}" opacity=".24"/><path d="${rows.join("")}" opacity=".52"/>
    <path d="${path(80, curve)}" stroke="#ce5725" stroke-width="2.4"/></g>`
    + [0.08, 0.26, 0.5, 0.72, 0.94].map(z =>
      `<circle transform="translate(${curve(z)})" r="4.4" stroke="#fff" stroke-width="2" fill="#d95a20"/>`).join("");
}

landscape();
buildControls(true);
render();

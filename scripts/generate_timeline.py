"""Render the two research timelines from the selected papers, without external fonts or assets."""

from html import escape


# Colours match the category series in the monthly counts chart.
TRACKS = {
    "driving": ("#ae4916", "#fff3e9", "Driving",
                "M3 15v-4l2-2 2-5h10l2 5 2 2v4M3 15h18M5 9h14M6 12h2m8 0h2M5 15v3m14-3v3"),
    "embodied": ("#185bb2", "#edf4ff", "Embodied AI",
                 "M4 20h14M7 20l1-5 7-5-5-5M6 5h4m-4 0L3 8m3-3L3 2M16 7a3 3 0 1 0 0 6 3 3 0 0 0 0-6ZM14 20l-1-5"),
    "general": ("#6847ad", "#f4effd", "General / Game",
                "M7 6h10q3 0 4 6l1 5q-1 4-6-1H8q-5 5-6 1l1-5q1-6 4-6ZM6 11h4M8 9v4m7-1h.2m2-2h.2"),
}


def render_timeline(data, language):
    """Years always refer to the first publication, including for later venue releases."""
    papers = {p["links"]["arxiv"]: p for p in data["papers"] if p.get("links", {}).get("arxiv")}
    entries = [(papers[g["id"]], g) for g in data.get("reading", []) if g.get("focus")]
    years = sorted({p["year"] for p, _ in entries})
    categories = data["categories"]
    zh = language == "zh"
    width, height = 270 + 246 * len(years), 90 + 120 * len(categories)
    title = "交互世界模型年度代表作" if zh else "Selected interactive world models by year"
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{title}</title>',
        '<desc id="desc">' + escape(", ".join(f'{p["year"]} {p["short"]}' for p, _ in entries)) + '</desc>',
        '<style>text{font-family:Inter,"Segoe UI",Arial,"Noto Sans CJK SC",sans-serif}</style>',
        '<rect width="100%" height="100%" rx="20" fill="#fbfcfe"/>',
        '<g fill="#1b3146" font-size="25" font-weight="700" text-anchor="middle">',
    ]
    for i, year in enumerate(years):
        x = 350 + 246 * i
        svg.append(f'<text x="{x}" y="47">{year}</text>')
    svg += ['</g>', '<path d="M40 38H180m-10-7 10 7-10 7" fill="none" stroke="#93a4b7" stroke-width="2"/>']
    for i, cat in enumerate(categories):
        color, bg, label, icon = TRACKS[cat["id"]]
        y = 124 + 120 * i
        svg += [
            f'<g transform="translate(0 {y})" fill="{color}">',
            f'<rect x="14" y="-54" width="{width-28}" height="108" rx="14" fill="{bg}"/>',
            f'<path transform="translate(32 -16) scale(1.4)" d="{icon}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>',
            f'<text x="76" y="7" font-weight="700" font-size="19">{escape(cat["name"] if zh else label)}</text>',
            f'<path d="M240 0H{width-38}m-10-6 10 6-10 6" stroke="{color}" fill="none" stroke-width="2" opacity=".5"/>',
        ]
        for p, g in entries:
            if p["category"] != cat["id"]:
                continue
            x = 350 + 246 * years.index(p["year"])
            focus = g["focus" if zh else "focus_en"]
            svg += [
                f'<g transform="translate({x} 0)" text-anchor="middle">',
                f'<circle r="7" stroke="{bg}" stroke-width="4"/>',
                f'<text y="-15" font-size="25" font-weight="700">{escape(p["short"])}</text>',
                f'<text y="32" fill="#34465b" font-size="18">{escape(focus)}</text>',
                '</g>',
            ]
        svg.append('</g>')
    return "\n".join(svg + ["</svg>", ""])

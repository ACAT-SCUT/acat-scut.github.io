"""Render homepage sections, research directions, and the publication archive."""

from collections import defaultdict
from datetime import date
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
CONTENT = ROOT / "content"


def text(value):
    return escape(str(value), quote=True)


def link(url, label, css_class=""):
    class_attr = f' class="{text(css_class)}"' if css_class else ""
    return f'<a{class_attr} href="{text(url)}">{text(label)}</a>'


def load(name):
    return json.loads((CONTENT / name).read_text(encoding="utf-8"))


def render_page(name, fragment):
    path = SITE / name
    html = path.read_text(encoding="utf-8")
    result, count = re.subn(
        r'(<main\b[^>]*>).*?(</main>)',
        lambda match: f"{match[1]}\n{fragment}\n{match[2]}",
        html,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise ValueError(f"{name}: expected a main element")
    path.write_text(result, encoding="utf-8")


def render_record(paper, labels):
    metadata = paper.get("venue") or ""
    authors = paper.get("authors") or ""
    archive_url = paper.get("url") or paper.get("scholar")
    title = link(archive_url, paper["title"]) if archive_url else text(paper["title"])
    tags = " ".join(
        link(f"?topic={quote(key)}", labels[key], "catalog-tag")
        for key in paper["topics"]
    ) or '<span class="catalog-tag catalog-unclassified">其他成果</span>'
    actions = []
    if paper.get("url") and paper.get("scholar") and paper["url"] != paper["scholar"]:
        actions.append(link(paper["scholar"], "Scholar"))
    actions.extend(
        link(resource["url"], resource["label"]) for resource in paper.get("links", [])
    )
    note = paper.get("publication_detail")
    if note:
        metadata += f" · {note}"
    meta_line = f'<p class="catalog-venue">{text(metadata)}</p>' if metadata else ""
    authors_line = f'<p class="catalog-authors">{text(authors)}</p>' if authors else ""
    attrs = f'data-topics="{text(" ".join(paper["topics"]))}"'
    alias = " ".join(filter(None, [paper.get("short"), paper.get("alternate_title")]))
    if alias:
        attrs += f' data-alias="{text(alias)}"'
    details = ""
    if paper.get("figure") or paper.get("series"):
        extra = ""
        if paper.get("summary"):
            extra += f'<p>{text(paper["summary"])}</p>'
        if paper.get("figure"):
            figure = paper["figure"]
            extra += f'<a href="{text(figure)}"><img src="{text(figure)}" alt="论文方法示意图" loading="lazy"></a>'
        if paper.get("series"):
            related = paper["series"]
            extra += link(f'#{related["id"]}', related["label"])
        details = f'<details class="catalog-detail"><summary>论文说明</summary>{extra}</details>'
    action_html = f'<span class="catalog-actions">{" ".join(actions)}</span>' if actions else ""
    return "\n".join(line for line in [
        f'<article class="catalog-record" id="{text(paper["id"])}" {attrs}>',
        f'<h3 class="catalog-title">{title}</h3>',
        authors_line, meta_line,
        f'<div class="catalog-meta">{tags}{action_html}</div>',
        details,
        "</article>",
    ] if line)


def render_publications(catalog, directions):
    papers = catalog["records"]
    labels = {d["id"]: d["short"] for d in directions}
    labels["other"] = "其他成果"
    years = defaultdict(list)
    seen = set()
    for paper in papers:
        key = paper["id"]
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", key) or key in seen:
            raise ValueError(f"Invalid or duplicate paper ID: {key}")
        seen.add(key)
        years[paper.get("year") or 0].append(paper)
    year_keys = sorted(years, reverse=True)
    legacy = "".join(
        f'<span id="papers-{direction}" class="preserved-anchor"></span>'
        + "".join(
            f'<span id="papers-{direction}-{year}" class="preserved-anchor"></span>'
            for year in (2024, 2025, 2026)
        )
        for direction in labels if direction != "other"
    )
    selector = '<button type="button" data-topic="" aria-pressed="true">全部论文</button>'
    selector += "".join(
        f'<button type="button" data-topic="{key}" aria-pressed="false">{text(label)}</button>'
        for key, label in labels.items()
        if key != "other" or any(not p["topics"] for p in papers)
    )
    year_options = "".join(
        f'<option value="{year}">{year if year else "年份未载"}</option>'
        for year in year_keys
    )
    total = len(papers)
    cutoff = date.fromisoformat(catalog["source"]["date"])
    cutoff_label = f"{cutoff.year} 年 {cutoff.month} 月 {cutoff.day} 日"
    sections = []
    for year in year_keys:
        heading = str(year) if year else "年份未载"
        records = "\n".join(render_record(p, labels) for p in years[year])
        sections.append(f'<section class="catalog-year" data-year="{year}" id="year-{year}"><h2>{heading}</h2>\n{records}\n</section>')
    return f'''<header class="page-head">
  <h1>论文成果</h1>
  <p>收录截至 <time datetime="{cutoff.isoformat()}">{cutoff_label}</time></p>
</header>
{legacy}
<div class="catalog-controls" hidden>
  <div class="catalog-filters" role="group" aria-label="按研究方向筛选">
    {selector}
  </div>
  <div class="catalog-tools">
    <label>搜索论文<input type="search" id="catalog-query" placeholder="题名、作者或期刊"></label>
    <label>年份<select id="catalog-year"><option value="">全部年份</option>{year_options}</select></label>
  </div>
</div>
<p class="catalog-count" role="status" data-total="{total}">共 {total} 条</p>
<p class="catalog-empty" hidden>没有符合条件的记录。可切换方向或清除关键词。</p>
<div class="catalog-list" id="catalog">
{chr(10).join(sections)}
</div>'''


def render_project(project):
    title = text(project["name"])
    if project.get("anchor"):
        title = link(f'projects.html#{project["anchor"]}', project["name"])
    note = project.get("note")
    if note:
        title += f'<span class="research-project-note">{text(note)}</span>'
    return title


def render_home_research(directions):
    rows = []
    for direction in directions:
        heading = link(f'research.html#{direction["id"]}', direction["title"])
        projects = "、".join(render_project(project) for project in direction["projects"])
        rows.append(f'''    <div class="research-row">
      <h3>{heading}</h3>
      <div>
        <p>{text(direction["summary"])}</p>
        <p class="research-projects"><strong>相关课题</strong> {projects}</p>
      </div>
    </div>''')
    return f'''<section class="section" id="research" aria-labelledby="research-title">
  <div class="section-heading"><h2 id="research-title">研究方向</h2></div>
  <div class="research-overview">
{chr(10).join(rows)}
  </div>
</section>'''


def render_research(directions, papers):
    by_id = {p["id"]: p for p in papers}
    navigation = " ".join(link(f'#{d["id"]}', d["short"]) for d in directions)
    sections = []
    for direction in directions:
        key = direction["id"]
        projects = [f'<li>{render_project(project)}</li>' for project in direction["projects"]]
        projects_html = (
            f'<div class="research-evidence"><h3>相关课题</h3><ul>{"".join(projects)}</ul></div>'
            if projects else ""
        )
        featured = []
        for paper_id in direction["featured"]:
            paper = by_id[paper_id]
            summary = f'｜{text(paper["summary"])}' if paper.get("summary") else ""
            featured.append(f'<li>{link(f"publications.html#{paper_id}", paper.get("short") or paper["title"])}{summary}</li>')
        sections.append(f'''<section class="section research-area" id="{key}">
  <div class="section-heading"><h2>{text(direction["title"])}</h2></div>
  <p>{text(direction["summary"])}</p>
  {projects_html}
  <div class="research-evidence">
    <h3>代表论文</h3>
    <ul>{"".join(featured)}</ul>
    {link(f"publications.html?topic={key}", "查看本方向论文", "research-filter-link")}
  </div>
</section>''')
    return f'''<header class="page-head"><h1>研究方向</h1></header>
<nav class="research-index" aria-label="研究方向目录">{navigation}</nav>
{chr(10).join(sections)}
<section class="section" id="projects">
  <div class="section-heading"><h2>科研项目</h2></div>
  <p>{link("projects.html", "查看纵向课题与产学研合作项目")}</p>
</section>'''


def render_news(items):
    recent = sorted(items, key=lambda item: item["month"], reverse=True)

    def rows(group):
        result = []
        for item in group:
            month = date.fromisoformat(item["month"] + "-01").strftime("%Y-%m")
            label = month.replace("-", ".")
            body = "".join(
                link(part["url"], part["text"]) if part.get("url") else text(part["text"])
                for part in item["parts"]
            )
            result.append(f'<li><time datetime="{month}">{label}</time><p>{body}</p></li>')
        return "\n".join(result)

    visible_count = 5
    archive = recent[visible_count:]
    archive_html = ""
    if archive:
        archive_html = f'''<details class="news-archive">
  <summary>往期动态（{len(archive)} 条）</summary>
  <ul class="news-list">
{rows(archive)}
  </ul>
</details>'''
    return f'''<section class="section" id="updates" aria-labelledby="news-title">
  <div class="section-heading"><h2 id="news-title">最新动态</h2></div>
  <ul class="news-list">
{rows(recent[:visible_count])}
  </ul>
{archive_html}
</section>'''


def update_home_section(section, fragment):
    home = SITE / "index.html"
    html = home.read_text(encoding="utf-8")
    html, count = re.subn(
        rf"(<!-- {section}:BEGIN -->).*?(<!-- {section}:END -->)",
        lambda match: f"{match[1]}\n{fragment}\n{match[2]}",
        html,
        flags=re.S,
    )
    if count != 1:
        raise ValueError(f"index.html: expected one {section} section marker")
    home.write_text(html, encoding="utf-8")


def version_asset(page, asset):
    path = SITE / page
    version = sha256((SITE / asset).read_bytes()).hexdigest()[:10]
    html = path.read_text(encoding="utf-8")
    html = re.sub(rf"({re.escape(asset)})\?v=[a-f0-9]+", rf"\g<1>?v={version}", html)
    path.write_text(html, encoding="utf-8")


def main():
    directions = load("research.json")
    catalog = load("publications.json")
    update_home_section("NEWS", render_news(load("news.json")))
    update_home_section("RESEARCH", render_home_research(directions))
    render_page("publications.html", render_publications(catalog, directions))
    render_page("research.html", render_research(directions, catalog["records"]))
    for page, assets in {
        "publications.html": ("publication-layout.css", "publication-navigation.js"),
        "research.html": ("publication-layout.css",),
        "index.html": ("home.css",),
        "join.html": ("home.css",),
    }.items():
        for asset in assets:
            version_asset(page, asset)
    print(f'Built {len(directions)} research sections and {len(catalog["records"])} publication records.')


if __name__ == "__main__":
    main()

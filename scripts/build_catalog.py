"""Render homepage sections, research directions, and the publication archive."""

import resources
from citations import author_line, venue_html, venue_line, venue_search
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


def render_record(paper, labels, selected):
    metadata = paper.get("venue") or ""
    authors = paper.get("authors") or ""
    archive_url = paper.get("url") or paper.get("scholar")
    title = link(archive_url, paper["title"]) if archive_url else text(paper["title"])
    tags = " ".join(
        link(f"?topic={quote(key)}", labels[key], "catalog-tag")
        for key in paper["topics"]
    ) or '<span class="catalog-tag catalog-unclassified">其他成果</span>'
    extras = [(item["label"], item["url"]) for item in paper.get("links", [])]
    if archive_url and archive_url.startswith("https://arxiv.org/abs/"):
        extras.append(("PDF", archive_url.replace("/abs/", "/pdf/")))
    if paper.get("scholar") and paper["scholar"] != archive_url:
        extras.append(("Scholar", paper["scholar"]))
    order = {"论文": 0, "PDF": 1, "预印本": 2, "数据集": 3, "代码": 4, "推文": 5, "Scholar": 6}
    actions = [
        link(url, "解读" if label == "推文" else label)
        for label, url in sorted(extras, key=lambda item: order.get(item[0], 7))
    ]
    meta_line = venue_line(paper)
    authors_line = author_line(paper)
    attrs = f'data-topics="{text(" ".join(paper["topics"]))}"'
    alias = " ".join(filter(None, [
        paper.get("short"), paper.get("alternate_title"), venue_search(metadata),
        paper.get("publication_detail"), authors if paper.get("display_authors") else None,
    ]))
    if alias:
        attrs += f' data-alias="{text(alias)}"'
    if paper["id"] in selected or paper.get("honor"):
        attrs += ' data-selected="1"'
    details = ""
    if paper.get("figure") or paper.get("series"):
        extra = ""
        if paper.get("summary"):
            extra += f'<p>{text(paper["summary"])}</p>'

        if paper.get("series"):
            related = paper["series"]
            extra += link(f'#{related["id"]}', related["label"])
        details = f'<details class="catalog-detail"><summary>论文说明</summary>{extra}</details>'
    preview = ""
    if paper.get("figure"):
        preview = f'<a class="method" href="{text(paper["figure"])}"><img alt="{text(paper.get("short", "论文"))}方法图" src="{text(paper["figure"])}" loading="lazy"></a>'
    action_html = f'<span class="catalog-actions">{" ".join(actions)}</span>' if actions else ""
    return "\n".join(line for line in [
        f'<article class="catalog-record" id="{text(paper["id"])}" {attrs}>',
        preview,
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
    selector = '<button type="button" data-topic="" aria-pressed="true">全部方向</button>'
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
    selected = {key for d in directions for key in d["featured"]}
    sections = []
    for year in year_keys:
        heading = str(year) if year else "年份未载"
        records = "\n".join(render_record(p, labels, selected) for p in years[year])
        sections.append(f'<section class="catalog-year" data-year="{year}" id="year-{year}"><h2>{heading}</h2>\n{records}\n</section>')
    return f'''<header class="page-head">
  <h1>论文成果</h1>
  <p>收录截至 <time datetime="{cutoff.isoformat()}">{cutoff_label}</time></p>
</header>
{legacy}
<div class="catalog-controls" hidden>
  <div class="catalog-tools">
    <label><input aria-label="搜索论文" type="search" id="catalog-query" placeholder="题名、作者或期刊"></label>
    <label><select aria-label="年份" id="catalog-year"><option value="">全部年份</option>{year_options}</select></label>
    <label><input type="checkbox" id="featured">精选论文</label>
  </div>
  <div class="catalog-filters" role="group" aria-label="按研究方向筛选">
    {selector}
  </div>

</div>
<div class="catalog-status">
  <p class="catalog-count" role="status" data-total="{total}">共 {total} 条</p>
  <span class="contribution-key"><sup>*</sup> 共同第一作者</span>
</div>
<p class="catalog-empty" hidden>没有符合条件的记录。可切换方向或清除关键词。</p>
<div class="catalog-list" id="catalog">
{chr(10).join(sections)}
</div>'''


def render_project_groups():
    groups = load("projects.json")
    sections = []
    for key, title in (("vertical", "纵向课题"), ("horizontal", "横向课题")):
        rows = []
        for item in groups[key]:
            period = f'<span class="project-period">{text(item["period"])}</span>' if item.get("period") else ""
            rows.append(
                f'<article id="{text(item["id"])}"><h4>{text(item["title"])}</h4>'
                f'<p class="project-metadata"><span class="project-funding">{text(item["funding"])}</span>{period}</p></article>'
            )
        sections.append(
            f'<section class="project-section" id="{key}"><h3>{title}</h3>'
            f'<div class="project-list project-groups">{chr(10).join(rows)}</div></section>'
        )
    return "\n".join(sections)


def render_project(project, page=""):
    title = text(project["name"])
    if project.get("anchor"):
        title = link(f'{page}#{project["anchor"]}', project["name"])
    note = project.get("note")
    if note:
        title += f'<span class="research-project-note">{text(note)}</span>'
    return title


def render_home_research(directions):
    rows = []
    for direction in directions:
        heading = link(f'research.html#{direction["id"]}', direction["title"])
        projects = "".join(f'<li>{render_project(project, "research.html")}</li>' for project in direction["projects"])
        rows.append(f'''    <div class="research-row">
      <h3>{heading}</h3>
      <div>
        <p>{text(direction["summary"])}</p>
        <div class="study-links"><details class="research-projects"><summary>相关课题（{len(direction["projects"])}）</summary><ul>{projects}</ul></details><a href="resources/{direction['id']}.html">相关学习资料 →</a></div>
      </div>
    </div>''')
    return f'''<section class="section" id="research" aria-labelledby="research-title">
  <div class="section-heading"><h2 id="research-title">研究方向</h2><a class="section-link" href="research.html">课题与论文 →</a></div>
  <div class="research-overview">
{chr(10).join(rows)}
  </div>
</section>'''


def render_research(directions, papers):
    by_id = {p["id"]: p for p in papers}
    diagrams = load("diagrams.json")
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
            venue = venue_html(paper)
            name = link(f"publications.html#{paper_id}", paper.get("short") or paper["title"])
            summary = text(paper.get("summary", ""))
            featured.append(f'<li><div>{name} <span>{venue}</span></div><div>{summary}</div></li>')
        diagram = diagrams[key]
        record = by_id[diagram["paper"]]
        asset = f"assets/{key}.svg"
        src = f"{asset}?v={sha256((SITE / asset).read_bytes()).hexdigest()[:10]}"
        caption = text(record.get("short") or record["title"]) + " · " + venue_html(record)
        citation = f'<a href="publications.html#{text(record["id"])}">{caption}</a>'
        sections.append(f'''<section class="section research-area" id="{key}">
  <div class="section-heading"><h2>{text(direction["title"])}</h2></div>
  <div class="direction-body"><div><p>{text(direction["summary"])}</p>
  {projects_html}</div>
  <figure class="study">
    <a class="enlarge" href="{src}" aria-label="放大查看 {text(record.get("short") or record["title"])} 方法示意图"><img src="{src}" alt="{text(diagram["alt"])}" width="500" height="230"></a>
    <figcaption>{citation}<span>{text(diagram["caption"])}</span></figcaption>
  </figure></div>
  <div class="research-evidence">
    <h3>代表论文</h3>
    <ul class="works">{"".join(featured)}</ul>
    <div class="study-destinations">{link(f"publications.html?topic={key}", "完整论文", "research-filter-link")}
    {link(f"resources/{key}.html", "相关学习资料", "research-filter-link")}</div>
  </div>
</section>''')
    return f'''<header class="page-head"><h1>研究方向</h1></header>
<nav class="research-index" aria-label="研究方向目录">{navigation}</nav>
{chr(10).join(sections)}
<section class="section" id="projects">
  <div class="section-heading"><h2>科研项目</h2></div>
  {render_project_groups()}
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

    return f'''<section class="section" id="updates" aria-labelledby="news-title">
  <div class="section-heading"><h2 id="news-title">最新动态</h2></div>
  <div class="news-window" role="region" aria-labelledby="news-title" tabindex="0">
    <ul class="news-list">
{rows(recent)}
    </ul>
  </div>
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
        "research.html": ("publication-layout.css", "studies.css", "studies.js"),
        "index.html": ("home.css", "news.js"),
        "join.html": ("home.css",),
    }.items():
        for asset in assets:
            version_asset(page, asset)
    for page in SITE.glob("*.html"):
        for asset in ("pages.css", "edition.css", "edition.js", "atmosphere.css", "atmosphere.js"):
            version_asset(page.name, asset)
    resources.render(directions)
    print(f'Built {len(directions)} research sections and {len(catalog["records"])} publication records.')


if __name__ == "__main__":
    main()

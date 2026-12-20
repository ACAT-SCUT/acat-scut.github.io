"""Build the five standalone reading lists with the research page's current site chrome."""
from hashlib import sha256
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
import json
import re

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
SHORT = dict(power="绿色计算", scheduling="算力与算电", llm="大模型与智能体", ts="时序预测", fl="边缘与联邦")


MOBILE = dict(power="节能", scheduling="调度", llm="大模型", ts="时序", fl="边缘与联邦")


# Keep previously shared fragment URLs working after removing the figure shortcuts.
LEGACY_REFS = {
    "power": ["TEVP", "SustainDC"],
    "scheduling": ["Carbon Aware Scheduler", "SustainCluster"],
    "llm": ["Hello-Agents", "LangGraph"],
    "ts": ["CycleNet", "RideBench"],
    "fl": ["Google Research · 联邦学习", "Flower"]
}


def entry(row, key, *, team_section):
    name, description, links, *flags = row
    year = flags.pop() if flags and type(flags[-1]) is int else None
    if year is not None and not 1900 <= year < 2100:
        raise ValueError(row)
    if not name or not description or not links or flags not in ([], [True], [False]):
        raise ValueError(row)
    title = escape(name)
    anchors = []
    for label, url in links.items():
        if urlsplit(url).scheme not in ("http", "https") or not urlsplit(url).hostname:
            raise ValueError(url)
        text = name if len(links) == 1 else label
        anchors.append(f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer" aria-label="{escape(name)} · {escape(label)}">{escape(text)}</a>')
    if len(anchors) == 1:
        title, destinations = anchors[0], ""
    else:
        destinations = f'<div class="destinations">{"".join(anchors)}</div>'
    badge = '<small>ACAT</small>' if flags == [True] and not team_section else ''
    if year:
        badge += f'<small class="year">{year}</small>'
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower())
    anchor = f' id="ref-{slug}" tabindex="-1"' if name in LEGACY_REFS[key] else ""
    return f'''<li{anchor}><h3>{title}{badge}</h3><p>{escape(description)}</p>{destinations}</li>'''


def render(directions):
    template = (SITE / "research.html").read_text()
    top, rest = template.split('<main id="main" tabindex="-1">')
    bottom = rest.split('</main>')[1]
    top = re.sub(r'(href|src)="(?!https?:|#)', r'\1="../', top)
    top = top.replace('class="back-to-top-page"', 'class="back-to-top-page library"')
    top = top.replace('</head>', '<link rel="stylesheet" href="../library.css?v=' + version('library.css') +
                      '">\n<script defer src="../library.js?v=' + version('library.js') + '"></script>\n</head>')
    (SITE / 'resources').mkdir(exist_ok=True)
    examples = json.loads((ROOT / "content/task-examples.json").read_text())
    for direction in directions:
        key = direction['id']
        title = escape(direction['title'])
        sample = examples[key]
        example = {k: escape(sample[k]) for k in ("body", "alt", "topic")}
        figure = f'assets/reading-{key}.svg'
        groups = json.loads((ROOT / 'content' / 'resources' / f'{key}.json').read_text())
        head = top.replace('研究方向 · ACAT', f'{title} · 学习资料 · ACAT').replace(
            'https://acat-scut.github.io/research.html', f'https://acat-scut.github.io/resources/{key}.html')
        toc, sections, tabs = [], [], []
        for other, label in SHORT.items():
            active = ' aria-current="page"' if other == key else ''
            tabs.append(f'<a href="{other}.html" aria-label="{label}"{active}><span>{label}</span><span>{MOBILE[other]}</span></a>')
        for i, group in enumerate(groups, 1):
            label = escape(group['title'])
            team_section = group['title'].startswith('团队')
            entries = '\n'.join(entry(row, key, team_section=team_section) for row in group['items'])
            toc.append(f'<a href="#part-{i}">{label}</a>')
            sections.append(f'''<section id="part-{i}"><h2><span>{i:02d}</span>{label}</h2>
<ul>{entries}</ul></section>''')
        description = title + '相关学习资料，涵盖' + '、'.join(escape(g['title']) for g in groups) + '。'
        head = re.sub(r'(description" content=")[^"]+', lambda m:m[1]+description, head)
        html = f'''{head}<main id="main" tabindex="-1">
<header class="library-head">
<div class="crumb"><a href="../research.html#{key}">研究方向</a> <span>/</span> 相关学习资料</div>
<h1>{title}</h1>
</header>
<nav class="subjects" aria-label="切换研究方向">{"".join(tabs)}</nav>
<figure class="task-example">
<div class="task-label"><strong>任务示意</strong><span>{example['topic']}</span></div>
<a class="enlarge" href="../{figure}?v={version(figure)}" aria-label="放大查看{title}示意图" data-caption="任务示意 · {example['topic']}">
<img src="../{figure}?v={version(figure)}" width="500" height="210" alt="{example['alt']}">
</a>
<figcaption><p>{example['body']}</p></figcaption>
</figure>
<div class="library-grid">
<div class="find" hidden><label><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6"/></svg><input type="search" placeholder="搜索本方向资料" aria-label="搜索本方向资料"></label><output aria-live="polite"></output></div>
<nav class="contents" aria-label="资料分类"><strong>本页目录</strong>{"".join(toc)}
<a class="papers" href="../publications.html?topic={key}">本方向论文 →</a></nav>
<div class="shelf">
<p class="empty" hidden>未找到相关资料，请更换关键词。</p>
{chr(10).join(sections)}
</div></div>
</main>{bottom}'''
        (SITE / 'resources' / f'{key}.html').write_text(html)


def version(name):
    return sha256((SITE / name).read_bytes()).hexdigest()[:10]

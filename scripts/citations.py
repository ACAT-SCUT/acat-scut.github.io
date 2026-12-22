"""Compact publication labels, independent of the full bibliographic fields."""
import re
from html import escape

# Match the identifying portion of older Scholar conference names.
CONFERENCES = {
    'IEEE Smartworld, Ubiquitous': 'IEEE SmartWorld/UIC/ScalCom/DigitalTwin/PriComp/Meta',
    'International Conference on Parallel and Distributed Systems': 'ICPADS',
    'International Conference on Hybrid Artificial Intelligence Systems': 'HAIS',
    'International Symposium on Cyberspace Safety and Security': 'CSS',
    'IEEE International Conference on Computational Science and Engineering': 'IEEE CSE/EUC',
    'International Conference on Cyber Security and Cloud Computing': 'CSCloud',
    'International Conference on Future Internet of Things and': 'FiCloud',
    'International Conference on P2P, Parallel, Grid, Cloud': '3PGCIC',
    'International Conference on Emerging Intelligent Data and Web': 'EIDWT',
    'Pacific-Asia Conference on Circuits': 'PACCS',
    'International Conference on Internet Technology and Applications': 'iTAP',
    'IEEE International Conference on Computer and Information': 'IEEE CIT',
    'International Workshop on Education Technology': 'ETCS',
    'World Congress on Intelligent Control and Automation': 'WCICA',
    'International Conference on Convergence Information Technology': 'ICCIT',
    'Multi-Symposiums on Computer and Computational Sciences': 'IMSCCS',
    'International Conference on Machine Learning and Cybernetics': 'ICMLC',
    'Asia-Pacific Web Conference': 'APWeb',
}

IEEE = {
    'Pattern Analysis and Machine Intelligence': 'TPAMI',
    'Neural Networks and Learning Systems': 'TNNLS',
    'Computers': 'TC', 'Mobile Computing': 'TMC', 'Cloud Computing': 'TCC',
    'Services Computing': 'TSC', 'Consumer Electronics': 'TCE', 'Networking': 'TON',
    'Information Forensics and Security': 'TIFS', 'Intelligent Transportation Systems': 'TITS',
    'Fuzzy Systems': 'TFS', 'Emerging Topics in Computational Intelligence': 'TETCI',
    'Network and Service Management': 'TNSM', 'Parallel and Distributed Systems': 'TPDS',
    'Wireless Communications': 'TWC', 'Industrial Informatics': 'TII',
    'Knowledge and Data Engineering': 'TKDE', 'Cybernetics': 'TCYB',
    'Sustainable Computing': 'TSUSC',
}
ALIASES = {
    **{'IEEE Transactions on ' + k: 'IEEE ' + v for k, v in IEEE.items()},
    'IEEE Internet of Things Journal': 'IEEE IoT-J',
    'ACM Transactions on Embedded Computing Systems': 'ACM TECS',
    'ACM Transactions on Internet Technology': 'ACM TOIT',
    'ACM Transactions on Internet Technology (TOIT)': 'ACM TOIT',
    'ACM Transactions on Architecture and Code Optimization': 'ACM TACO',
    'ACM Computing Surveys (CSUR)': 'ACM Computing Surveys',
    'Future Generation Computer Systems': 'FGCS',
    'Sustainable computing: informatics and systems': 'Sustainable Computing: Informatics and Systems',
    'Building simulation': 'Building Simulation',
    'Soft computing': 'Soft Computing',
    'Cluster computing': 'Cluster Computing',
    'International Journal of Grid and High Performance Computing (IJGHPC)': 'IJGHPC',
    'CMES-Computer Modeling in Engineering and Sciences': 'CMES',
    'Journal of South China University of Technology (Natural Science Edition)': '华南理工大学学报（自然科学版）',
    '华南理工大学学报: 自然科学版': '华南理工大学学报（自然科学版）',
    '华南理工大学学报 (自然科学版)': '华南理工大学学报（自然科学版）',
    '广州大学学报 (自然科学版)': '广州大学学报（自然科学版）',
    '南昌大学学报 (理科版)': '南昌大学学报（理科版）',
    '南昌大学学报: 工科版': '南昌大学学报（工科版）',
    'Journal of National University of Defense Technology': '国防科技大学学报',
    'Computer Engineering & Science': '计算机工程与科学',
    'Application Research of Computers': '计算机应用研究',
}


def venue_name(raw):
    if raw.startswith('arXiv preprint'):
        return 'arXiv'
    for phrase, short in CONFERENCES.items():
        if phrase.lower() in raw.lower():
            return short
    name = re.split(r' · |/(?=Guofang|Jisuanji)', raw)[0]
    name = re.split(r'\s+\d|,\s*\d', name, maxsplit=1)[0].strip()
    return ALIASES.get(name, name)


def venue_search(raw):
    """Index both forms even if a curated record only supplies the acronym."""
    name = venue_name(raw)
    variants = [raw]
    variants.extend(full for full, short in ALIASES.items() if short == name and full not in raw)
    variants.extend(full for full, short in CONFERENCES.items() if short == name and full not in raw)
    return ' '.join(variants)


def venue_html(paper):
    raw = paper.get('venue') or ''
    name = venue_name(raw)
    year = paper.get('year')
    label = ' '.join(str(v) for v in (name, year) if v)
    if not label:
        return ''
    honors = [s for s in raw.split(' · ') if s in ('Oral', 'Spotlight')]
    if paper.get('honor'):
        honors.append(paper['honor'])
    badges = ''.join(f' <strong class="honor">{escape(s)}</strong>' for s in honors)
    return escape(label) + badges


def venue_line(paper):
    citation = venue_html(paper)
    return f'<p class="catalog-venue">{citation}</p>' if citation else ''


def author_line(paper):
    authors = [a.strip() for a in re.split('[,，]', paper.get('display_authors') or paper['authors']) if a.strip()]
    matches = [i for i, a in enumerate(authors)
               if a.casefold() in ('weiwei lin', 'wei-wei lin', 'ww lin', 'w lin', '林伟伟')]
    lead = matches[0] if len(matches) == 1 else None
    equal = paper.get('equal_contributors', [])
    if any(a not in authors for a in equal):
        raise ValueError('Unknown equal contributor: ' + paper['id'])
    names = []
    for i, author in enumerate(authors):
        name = escape(author)
        if i == lead:
            name = f'<b>{name}</b>'
        if author in equal:
            name += '<sup aria-label="共同第一作者">*</sup>'
        names.append(name)
    sep = '、' if '林伟伟' in authors else ', '
    return f'<p class="catalog-authors">{sep.join(names)}</p>' if names else ''

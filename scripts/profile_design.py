"""Build self-contained SVG assets and a local Markdown preview; no publishing."""
from copy import deepcopy
from html import escape
from pathlib import Path
import argparse
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
INK, PANEL, BLUE, CYAN, WHITE, MUTED = '#081526', '#10233F', '#4F8EFF', '#22D3EE', '#F8FAFC', '#A8B6C9'


def svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>'
            f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="20" '
            f'fill="{INK}" stroke="#274363"/>{body}</svg>')


def text(x, y, value, size=16, fill=WHITE, weight=400, extra=''):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-family="Segoe UI,Arial,sans-serif" '
            f'font-size="{size}" font-weight="{weight}" {extra}>{escape(value)}</text>')


def brand(filename, x, y, prefix):
    """Embed real local vector paths, with collision-free IDs and no network dependencies."""
    source = ET.parse(ROOT / 'assets/tech-logos' / filename).getroot()
    ids = {node.attrib['id']: prefix + node.attrib['id'] for node in source.iter() if 'id' in node.attrib}
    source = deepcopy(source)
    for node in source.iter():
        for key, value in list(node.attrib.items()):
            if key == 'id':
                node.set(key, ids[value])
            else:
                for original, unique in ids.items():
                    value = value.replace(f'url(#{original})', f'url(#{unique})')
                    if value == '#' + original:
                        value = '#' + unique
                node.set(key, value)
        if 'd' in node.attrib:
            # Three decimals are below a thousandth of a rendered pixel at logo size.
            node.set('d', re.sub(r'-?\d*\.\d{4,}', lambda match: f'{float(match[0]):.3f}'.rstrip('0').rstrip('.'), node.attrib['d']))
    source.set('x', str(x)); source.set('y', str(y))
    source.set('width', '44'); source.set('height', '44')
    source.set('preserveAspectRatio', 'xMidYMid meet')
    return '\n'.join(line.rstrip() for line in ET.tostring(source, encoding='unicode').splitlines())


def panel(name, title, subtitle, entries):
    rows = (len(entries) + 2) // 3
    height = 88 + rows * 112
    body = text(24, 36, title, 23, weight=650) + text(24, 61, subtitle, 12, MUTED)
    for index, (label, logo) in enumerate(entries):
        col, row = index % 3, index // 3
        center, top = 80 + col * 140, 81 + row * 112
        if logo:
            body += f'<rect x="{center-31}" y="{top}" width="62" height="62" rx="14" fill="{WHITE}"/>'
            body += brand(logo, center-22, top+9, name+str(index))
        else:
            # A typographic label is deliberately not presented as an official logo.
            body += f'<rect x="{center-37}" y="{top+7}" width="74" height="48" rx="9" fill="{PANEL}" stroke="#355478"/>'
            body += text(center, top+37, label, 15, CYAN, 600, 'text-anchor="middle"')
        body += text(center, top+86, label, 15, WHITE, 500, 'text-anchor="middle"')
    (ROOT / 'assets/tech-panels' / f'{name}.svg').write_text(svg(440, height, body, title), encoding='utf-8')


def build_assets():
    assets = ROOT / 'assets'
    body = '<path d="M24 42h56M24 49h32" stroke="#22D3EE" stroke-width="3"/>'
    body += text(100, 49, 'APPLIED AI / DATA / ENGINEERING', 15, CYAN, 600)
    body += text(44, 137, 'Saad Sahraoui', 66, weight=700)
    body += text(48, 183, 'AI & Data Science Engineering Student', 25, MUTED)
    body += text(48, 239, 'Model the problem. Build the system.', 23)
    body += '<path d="M44 290h1112" stroke="#29435F"/>'
    body += text(48, 325, 'INDIA  /  ENSAM RABAT', 15, CYAN, 600)
    body += text(1154, 325, 'MOROCCO  /  PFA & PFE OPPORTUNITIES', 14, MUTED, extra='text-anchor="end"')
    body += '<g fill="none" stroke="#294D70"><path d="M820 78h290v172H820zM820 121h290M820 164h290M820 207h290M878 78v172M936 78v172M994 78v172M1052 78v172"/></g>'
    body += '<path d="m840 213 38-42 39 17 39-78 42 55 39-27 53 56" fill="none" stroke="#4F8EFF" stroke-width="3"/>'
    for x, y, color in [(840,213,CYAN),(917,188,CYAN),(956,110,WHITE),(1037,138,'#8B5CF6'),(1090,194,CYAN)]:
        body += f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>'
    body += text(839, 271, 'DATA', 12, MUTED) + text(945, 271, 'MODEL', 12, MUTED) + text(1057, 271, 'SYSTEM', 12, MUTED)
    (assets/'profile-banner.svg').write_text(svg(1200,360,body,'Saad Sahraoui — AI and Data Science engineering student at ENSAM Rabat'),encoding='utf-8')
    mobile = text(30,46,'AI / DATA / ENGINEERING',18,CYAN,600)
    mobile += text(30,123,'Saad',61,weight=700)+text(30,188,'Sahraoui',61,weight=700)
    mobile += text(32,238,'AI & Data Science',25,MUTED)+text(32,274,'Engineering Student',25,MUTED)
    mobile += '<path d="m32 387 68-49 68 22 68-65 68 48 68-29 68 46" fill="none" stroke="#4F8EFF" stroke-width="3"/>'
    mobile += '<g fill="#22D3EE"><circle cx="32" cy="387" r="6"/><circle cx="168" cy="360" r="6"/><circle cx="236" cy="295" r="6"/><circle cx="440" cy="374" r="6"/></g>'
    mobile += text(32,447,'INDIA / ENSAM RABAT',20,CYAN,600)+text(32,482,'Open to PFA & PFE internships',19,MUTED)
    (assets/'profile-banner-mobile.svg').write_text(svg(520,520,mobile,'Saad Sahraoui — engineering student, mobile composition'),encoding='utf-8')
    panels = [
      ('languages','Languages','Project use + academic exposure, detailed below',[('Python','python-original.svg'),('C','c-original.svg'),('JavaScript','javascript-original.svg'),('PHP','php-original.svg'),('SQL',None),('Java','java-original.svg'),('C++','cplusplus-original.svg')]),
      ('data-science','Data science & ML','Used in documented academic projects',[('NumPy','numpy-original.svg'),('pandas','pandas-original.svg'),('scikit-learn','scikitlearn-original.svg'),('Matplotlib','matplotlib-original.svg'),('Seaborn','seaborn-original.svg'),('Jupyter','jupyter-original.svg')]),
      ('vision-learning','Vision & neural networks','Computer vision / TensorFlow-Keras MLPs',[('OpenCV','opencv-original.svg'),('TensorFlow','tensorflow-original.svg'),('Keras','keras-original.svg'),('scikit-image',None),('GLCM',None),('MLP / ANN',None)]),
      ('business-intelligence','Business intelligence','MetroPT-3 / historical sensor analytics',[('Power BI','powerbi.svg'),('Power Query',None),('DAX',None),('ETL',None),('Data models',None),('OLAP',None)]),
      ('web','Applications & APIs','Implemented across SaadRent, ML APIs and dashboards',[('React','react-original.svg'),('Laravel','laravel-original.svg'),('FastAPI','fastapi-original.svg'),('Streamlit','streamlit-original.svg'),('Tailwind CSS','tailwindcss-original.svg'),('Bootstrap','bootstrap-original.svg')]),
      ('databases-tools','Databases & engineering','Project-backed tools; supplementary exposure below',[('MySQL','mysql-original.svg'),('Redis','redis-original.svg'),('Git','git-original.svg'),('GitHub','github-original.svg'),('VS Code','vscode-original.svg'),('Linux','linux-plain.svg')]),
      ('academic','Academic & CV-listed','Coursework and self-declared developer toolkit',[('MongoDB','mongodb-original.svg'),('Cassandra','cassandra-original.svg'),('Oracle','oracle-original.svg'),('Angular','angular-original.svg'),('Docker','docker-original.svg'),('HTML5','html5-original.svg'),('CSS3','css3-original.svg')]),
    ]
    for args in panels:
        panel(*args)


def preview():
    from markdown_it import MarkdownIt
    directory = ROOT / 'docs/profile-redesign'
    css = (directory/'preview.css').read_text(encoding='utf-8')
    parser = MarkdownIt('commonmark', {'html':True}).enable('table')
    for label, file in [('before',directory/'README.before.md'),('after',ROOT/'README.md')]:
        html = parser.render(file.read_text(encoding='utf-8'))
        if label == 'before':
            html = html.replace('./assets/profile-banner.svg', './assets/profile-banner.original.svg')
        used = {}
        def heading(match):
            level, content = match[1], match[2]
            plain = re.sub('<[^>]+>', '', content).lower()
            slug = ''.join(character for character in plain if character.isalnum() or character in '-_ ').replace(' ', '-')
            count = used.get(slug, 0); used[slug] = count + 1
            return f'<h{level} id="{slug}{"-"+str(count) if count else ""}">{content}</h{level}>'
        html = re.sub(r'<h([1-6])>(.*?)</h\1>', heading, html)
        (directory/f'preview-{label}.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="/"><style>'+css+'</style></head><body><article class="markdown-body">'+html+'</article></body></html>',encoding='utf-8')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preview',action='store_true')
    args=parser.parse_args()
    build_assets()
    if args.preview:
        preview()

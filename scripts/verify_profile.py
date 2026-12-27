"""Verify the current light profile against the portfolio and protected files."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import argparse
import json
import re
import subprocess
import xml.etree.ElementTree as ET

from markdown_it import MarkdownIt

ROOT=Path(__file__).resolve().parents[1]
AUDIT=ROOT/'docs/profile-correction'


class Document(HTMLParser):
    def __init__(self,html):
        super().__init__(convert_charrefs=True)
        self.links,self.images,self.stack,self.headings=[],[],[],[]
        self.current=None
        self.feed(html)
        assert not self.stack, f'Unclosed HTML: {self.stack}'

    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        assert tag not in ('script','style','iframe','object')
        assert not any(k.startswith('on') for k in attrs)
        if tag not in ('img','source','br','hr','input','meta','link','wbr'):
            self.stack.append(tag)
        if tag=='a':
            assert attrs.get('href'), 'Empty destination'
            self.links.append(attrs['href'])
        if tag in ('img','source'):
            self.images.append(attrs.get('src',attrs.get('srcset','')))
            if tag=='img':
                assert 'alt' in attrs, 'Missing alternative text attribute'
        if re.fullmatch('h[1-6]',tag):
            self.current=[tag,'']

    def handle_endtag(self,tag):
        if tag in ('img','source','br','hr','input','meta','link','wbr'):
            return
        assert self.stack and self.stack.pop()==tag, f'Incorrect HTML nesting: {tag}'
        if self.current and self.current[0]==tag:
            self.headings.append(tuple(self.current));self.current=None

    def handle_data(self,value):
        if self.current:
            self.current[1]+=value


def verify():
    readme=(ROOT/'README.md').read_text(encoding='utf-8')
    html=MarkdownIt('commonmark',{'html':True}).enable('table').render(readme)
    document=Document(html)
    checks=[]
    def check(condition,label):
        assert condition,label
        checks.append(label)
    projects=json.loads((AUDIT/'projects.json').read_text(encoding='utf-8'))
    source=json.loads((AUDIT/'portfolio-source.json').read_text(encoding='utf-8'))
    portfolio_repos={u for p in source['projects'] for u in p['links'] if u.startswith('https://github.com/') and '/blob/' not in u}
    project_repos={u for p in projects for _,_,u in p['resources'] if u.startswith('https://github.com/') and '/blob/' not in u}
    check(portfolio_repos==project_repos,'Repository selection exactly matches portfolio project list')
    check(len(projects)==9,'Nine portfolio projects, including Interactive Portfolio')
    check([project['key'] for project in projects[:3]] == ['machineguard', 'gripper', 'bi'], 'Industrial projects lead the profile')
    check('Focused on Industrial AI · Computer Vision · Machine Learning' in readme, 'Industrial AI positioning is explicit')
    check('a two-month PFA internship' in readme, 'Two-month PFA internship focus')
    check('Data Processing API' not in readme,'Unwanted project completely removed from README')
    check([title for tag,title in document.headings if tag=='h3'][:9]==[p['title'] for p in projects],'Detailed headings match project table order')
    table=readme.split('| Project | Description | Technologies | Resources |',1)[1].split('\n### ',1)[0]
    check(sum(line.startswith('| **') for line in table.splitlines())==9,'Four-column project table contains nine rows')
    for p in projects:
        check(p['title'] in table, 'Project table entry: '+p['title'])
        for _,_,url in p['resources']:
            check(url in document.links, 'Existing resource retained: '+url)
        detail=readme.split('### '+p['title']+'\n',1)[1].split('\n### ',1)[0].split('\n## ',1)[0]
        check('project-previews/' not in detail and 'screenshots/' not in detail,'No application screenshot: '+p['title'])
    check('tech-panels/' not in readme and '<details>' not in readme,'Old dark gallery and badge archive no longer rendered')
    check('tokyonight' not in readme and 'theme=dark' not in readme and 'contribution-snake-dark' not in readme,'Rendered profile uses light assets and widget parameters')
    check('img.shields.io/badge/' not in readme and 'skillicons.dev' not in readme,'Obsolete technology badges removed')
    check('VIEW MY CV' in readme and 'DOWNLOAD MY CV' in readme,'Two accessible CV button names')
    check('/blob/main/saad_sahraoui_cv.pdf' in readme and '/raw/refs/heads/main/saad_sahraoui_cv.pdf' in readme,'Distinct GitHub view and direct-download URLs')
    check(sum('tech-stack/' in u for u in document.images)==8,'Eight compact technology categories')
    from profile_design import CATEGORIES, LOGOS
    check(all(label in LOGOS for _,_,items in CATEGORIES for label in items),'Every technology gallery item has a real local logo')
    for row in range(1,5):
        root=ET.parse(ROOT/f'assets/tech-stack/row-{row}.svg').getroot()
        cards=[child for child in root if child.tag.endswith('svg')]
        check(len(cards)==2 and [card.get('x') for card in cards]==['0','436'],f'Two parallel cards in desktop row {row}')
    check(document.links.count('https://www.kaggle.com/saadsahraoui')==2,'Kaggle profile appears in hero and contact navigation')
    for required in ['komarev.com','img.shields.io/github/followers','/cards/stats?','/cards/repos-per-language?','streak-stats.demolab.com','trophy.ryglcloud.net','quotes-github-readme','contribution-snake.svg']:
        check(any(required in u for u in document.images),'Widget preserved: '+required)
    for url in document.images+document.links:
        if not url or url.startswith(('#','http:','https:','mailto:','tel:')):
            continue
        p=(ROOT/unquote(urlsplit(url).path)).resolve()
        check(p.is_relative_to(ROOT) and p.is_file(),'Local resource resolves: '+url)
    for filename,digest in json.loads((AUDIT/'protected.json').read_text()).items():
        if filename in ('assets/contribution-snake.svg', 'assets/contribution-snake-dark.svg'):
            # The daily workflow updates these files. Compare with the checked-out version.
            committed = subprocess.check_output(['git', 'show', f'HEAD:{filename}'], cwd=ROOT)
            digest = sha256(committed).hexdigest()
        check(sha256((ROOT/filename).read_bytes()).hexdigest()==digest,'Protected file unchanged: '+filename)
    local_svg={ROOT/unquote(urlsplit(u).path) for u in document.images if u.endswith('.svg') and not u.startswith('http')}
    for path in local_svg:
        root=ET.parse(path).getroot()
        check(root.tag.endswith('svg'),'Valid displayed SVG: '+str(path.relative_to(ROOT)))
        ids=[]
        for node in root.iter():
            assert node.tag.split('}')[-1] not in {'script','foreignObject','iframe'}
            if node.get('id'):
                ids.append(node.get('id'))
            for key,value in node.attrib.items():
                assert not key.startswith('on')
                if key.endswith('href'):
                    assert value.startswith('#') or (node.tag.split('}')[-1]=='image' and value.startswith('data:image/png;base64,')), f'External reference in {path.name}'
        assert len(ids)==len(set(ids)),f'Duplicate SVG IDs: {path.name}'
    result={'checks':len(checks),'passed':True,'projects':len(projects),'results':checks}
    (AUDIT/'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='results'}))
    return document


def links(document):
    import requests
    urls=sorted({u for u in document.links+document.images if u.startswith('https:')})
    def get(url):
        try:
            with requests.get(url,timeout=15,stream=True) as response:
                return {'url':url,'status':response.status_code,'final_url':response.url,'type':response.headers.get('Content-Type'),'disposition':response.headers.get('Content-Disposition')}
        except requests.RequestException as exc:
            return {'url':url,'error':str(exc)}
    with ThreadPoolExecutor(max_workers=6) as pool:
        results=list(pool.map(get,urls))
    (AUDIT/'links.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'external_checked':len(results),'statuses':dict(Counter(str(r.get('status','error')) for r in results))}))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--links',action='store_true')
    args=parser.parse_args()
    document=verify()
    if args.links:
        links(document)

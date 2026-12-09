"""Check README preservation, local resources, SVG safety and optional live links."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import argparse
import json
import re
import xml.etree.ElementTree as ET

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'docs/profile-redesign'


class Document(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.links, self.images, self.headings, self.tags, self.ends = [], [], [], [], []
        self.heading = None
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs); self.tags.append(tag)
        if tag == 'a' and attrs.get('href'):
            self.links.append(attrs['href'])
        if tag in ('img', 'source'):
            self.images.append(attrs.get('src', attrs.get('srcset', '')))
        if re.fullmatch('h[1-6]', tag):
            self.heading = [tag, '']
        assert not any(key.startswith('on') for key in attrs), 'Inline event handler'

    def handle_data(self, value):
        if self.heading:
            self.heading[1] += value

    def handle_endtag(self, tag):
        self.ends.append(tag)
        if self.heading and tag == self.heading[0]:
            self.headings.append(tuple(self.heading)); self.heading = None


def render(path):
    return MarkdownIt('commonmark', {'html': True}).enable('table').render(path.read_text(encoding='utf-8'))


def verify():
    before, after = Document(render(AUDIT/'README.before.md')), Document(render(ROOT/'README.md'))
    checks = []
    def check(ok, description):
        assert ok, description
        checks.append(description)
    check(set(before.links) <= set(after.links), 'All original rendered destinations retained')
    check(set(before.images) <= set(after.images), 'All original image/widget references retained')
    check(set(before.headings) <= set(after.headings), 'All original section and project headings retained')
    check(not set(after.tags) & {'script','iframe','style','object'}, 'README uses static GitHub-compatible HTML')
    void = {'img','source','br','hr','input','link','meta','wbr'}
    check(Counter(tag for tag in after.tags if tag not in void) == Counter(tag for tag in after.ends if tag not in void), 'Rendered HTML tags are balanced')
    for url in after.images + after.links:
        if not url or url.startswith(('#','http:','https:','mailto:','tel:')):
            continue
        path = (ROOT / unquote(urlsplit(url).path)).resolve()
        check(path.is_relative_to(ROOT) and path.is_file(), f'Local resource exists: {url}')
    preserved = json.loads((AUDIT/'preservation.json').read_text())
    for name, digest in preserved.items():
        if name == 'README.md':
            path = AUDIT/'README.before.md'
        elif name == 'assets/profile-banner.svg':
            path = ROOT/'assets/profile-banner.original.svg'
        else:
            path = ROOT/name
        check(sha256(path.read_bytes()).hexdigest() == digest, f'Original bytes preserved: {name}')
    for path in (ROOT/'assets').rglob('*.svg'):
        root = ET.parse(path).getroot()
        check(root.tag.endswith('svg'), f'Valid SVG: {path.relative_to(ROOT)}')
        for node in root.iter():
            assert node.tag.split('}')[-1] not in {'script','foreignObject','iframe'}
            for key, value in node.attrib.items():
                assert not key.startswith('on')
                if key.endswith('href'):
                    assert value.startswith('#'), f'External SVG reference in {path.name}'
    readme = (ROOT/'README.md').read_text(encoding='utf-8')
    check('both still planned' not in readme, 'Delivered MLP and Streamlit replace obsolete planned status')
    for fact in ['43 of 51','66 false alerts','68 false alerts','53.50%','52.91%','0.2903','0.2585','0.2885','52.27%','19.2.5','11.51.0','No public repository verified']:
        check(fact in readme, f'Verified fact / limitation retained: {fact}')
    result = {'checks':len(checks),'results':checks,'original_links':len(set(before.links)),
              'original_images':len(set(before.images)),'original_headings':len(before.headings),
              'new_local_panels':len(list((ROOT/'assets/tech-panels').glob('*.svg')))}
    (AUDIT/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:value for key,value in result.items() if key != 'results'}))
    return after


def links(document):
    import requests
    urls=sorted({url for url in document.links+document.images if url.startswith('https:')})
    def request(url):
        try:
            response=requests.get(url,timeout=12,headers={'User-Agent':'ProfileReadmeAudit/1.0'},stream=True)
            result={'url':url,'status':response.status_code,'final_url':response.url}
            response.close(); return result
        except requests.RequestException as error:
            return {'url':url,'error':str(error)}
    results=list(ThreadPoolExecutor(max_workers=6).map(request,urls))
    (AUDIT/'links.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps({'external_checked':len(results),'statuses':dict(Counter(str(row.get('status','error')) for row in results))}))


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--links',action='store_true')
    args=parser.parse_args()
    document=verify()
    if args.links:
        links(document)

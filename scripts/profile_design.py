"""Build the light GitHub profile assets, README and a local GFM-like preview."""
from copy import deepcopy
from base64 import b64encode
from html import escape
from pathlib import Path
import argparse
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'docs/profile-correction'
ASSETS = ROOT / 'assets'
BLUE, INK, MUTED, BORDER, SURFACE = '#2563EB', '#172554', '#475569', '#DBEAFE', '#F4F8FF'
LOGOS = {
    'Python':'python-original.svg', 'C':'c-original.svg', 'C++':'cplusplus-original.svg',
    'Java':'java-original.svg', 'JavaScript':'javascript-original.svg', 'PHP':'php-original.svg',
    'NumPy':'numpy-original.svg', 'pandas':'pandas-original.svg', 'scikit-learn':'scikitlearn-original.svg',
    'Matplotlib':'matplotlib-original.svg', 'Seaborn':'seaborn-original.svg', 'Jupyter':'jupyter-original.svg',
    'OpenCV':'opencv-original.svg', 'TensorFlow':'tensorflow-original.svg', 'Keras':'keras-original.svg',
    'Power BI':'powerbi.svg', 'React':'react-original.svg', 'Laravel':'laravel-original.svg',
    'Tailwind CSS':'tailwindcss-original.svg', 'FastAPI':'fastapi-original.svg', 'Streamlit':'streamlit-original.svg',
    'MySQL':'mysql-original.svg', 'MongoDB':'mongodb-original.svg', 'Redis':'redis-original.svg',
    'Cassandra':'cassandra-original.svg', 'Oracle':'oracle-original.svg', 'Git':'git-original.svg',
    'GitHub':'github-original.svg', 'VS Code':'vscode-original.svg', 'Docker':'docker-original.svg',
    'Linux':'linux-plain.svg', 'HTML5':'html5-original.svg', 'CSS3':'css3-original.svg',
    'PowerShell':'powershell-original.svg', 'Kaggle':'kaggle-original.svg',
}
CATEGORIES = [
    ('languages','Programming languages',['Python','C','JavaScript','PHP','Java','C++']),
    ('data-science','Data science & machine learning',['NumPy','pandas','scikit-learn','Matplotlib','Seaborn','Jupyter']),
    ('vision','Image processing & computer vision',['OpenCV']),
    ('neural','Deep learning & neural networks',['TensorFlow','Keras']),
    ('business-intelligence','Business intelligence & analytics',['Power BI']),
    ('web','Web development & APIs',['React','Laravel','FastAPI','Streamlit','Tailwind CSS']),
    ('databases','Databases',['MySQL','Redis','MongoDB','Oracle','Cassandra']),
    ('tools','Tools & development environment',['Git','GitHub','VS Code','PowerShell','Docker','Linux']),
]
PATHS = {
    'resume':'<path d="M7 3h7l4 4v14H7zM14 3v5h4M10 12h5M10 16h5"/>',
    'report':'<path d="M7 3h7l4 4v14H7zM14 3v5h4M10 12h5M10 16h5"/>',
    'download':'<path d="M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5"/>',
    'email':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 6 9 7 9-7"/>',
    'portfolio':'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
    'presentation':'<path d="M3 4h18M5 4v12h14V4M12 16v5m-4 0 4-3 4 3M8 12l3-4 3 2 3-3"/>',
    'external-link':'<path d="M13 4h7v7m0-7L10 14M10 5H4v15h15v-6"/>',
    'documentation':'<path d="M12 6c-3-2-6-2-10-1v15c4-1 7-1 10 1 3-2 6-2 10-1V5c-4-1-7-1-10 1v15"/>',
}


def svg(width, height, body, title, background=True):
    frame = f'<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="14" fill="{SURFACE}" stroke="{BORDER}"/>' if background else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>{frame}{body}</svg>\n'


def text(x, y, label, size=16, color=INK, weight=400, extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="Segoe UI,Arial,sans-serif" font-size="{size}" font-weight="{weight}" {extra}>{escape(label)}</text>'


def write(path, value):
    target = ROOT/path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(value, encoding='utf-8', newline='\n')


def brand(filename, x, y, size, prefix):
    node = deepcopy(ET.parse(ASSETS/'tech-logos'/filename).getroot())
    ids = {n.attrib['id']:prefix+n.attrib['id'] for n in node.iter() if 'id' in n.attrib}
    for n in node.iter():
        for key, value in list(n.attrib.items()):
            if key == 'id':
                n.set(key, ids[value])
            else:
                for old, new in ids.items():
                    value = value.replace(f'url(#{old})', f'url(#{new})')
                    if value == '#'+old:
                        value = '#'+new
                n.set(key, value)
        if 'd' in n.attrib:
            n.set('d', re.sub(r'-?\d*\.\d{4,}', lambda m: f'{float(m[0]):.3f}'.rstrip('0').rstrip('.'), n.attrib['d']))
    node.attrib.update(x=str(x), y=str(y), width=str(size), height=str(size), preserveAspectRatio='xMidYMid meet')
    return '\n'.join(line.rstrip() for line in ET.tostring(node, encoding='unicode').splitlines())


def icon(name, x=0, y=0, size=24, color=BLUE):
    if name in ('github','linkedin','kaggle'):
        return brand(name+'-original.svg', x, y, size, name+str(x)+str(y))
    return f'<g transform="translate({x} {y}) scale({size/24})" fill="none" stroke="{color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{PATHS[name]}</g>'


def button(name, label, symbol, width=145, filled=False, color=BLUE):
    height=44
    fill=color if filled else '#EFF6FF'
    fg='#FFFFFF' if filled else '#1E40AF'
    body=f'<rect x=".5" y=".5" width="{width-1}" height="43" rx="10" fill="{fill}" stroke="{color if filled else BORDER}"/>'
    body+=icon(symbol,14,11,22,fg)+text(46,28,label,15,fg,600)
    write(f'assets/buttons/{name}.svg',svg(width,height,body,label,False))


def build_profile_banners():
    body = text(46, 83, 'Saad Sahraoui', 58, INK, 700)
    body += text(49, 130, 'AI & Data Science Engineering Student', 26, '#1E40AF')
    body += text(49, 184, 'Industrial AI · Computer Vision · Machine Learning', 24, '#1E40AF', 600)
    body += '<path d="M48 226h1104" stroke="#DBEAFE"/>'
    body += text(49, 263, 'INDIA · ENSAM Rabat · Morocco', 16, '#1E40AF', 600)
    body += text(1150, 263, 'Seeking a 2-month PFA internship', 16, MUTED, extra='text-anchor="end"')
    body += '<g fill="none" stroke="#93C5FD" stroke-width="2"><path d="M920 50h190v135H920zM951 80h128v75H951zM983 50v135M1046 50v135M920 117h190"/></g><g fill="#2563EB"><circle cx="951" cy="80" r="5"/><circle cx="1046" cy="117" r="5"/><circle cx="1079" cy="155" r="5"/></g>'
    write('assets/profile-banner.svg', svg(1200, 300, body, 'Saad Sahraoui — AI & Data Science Engineering Student focused on Industrial AI'))
    body = text(30, 68, 'Saad', 50, INK, 700) + text(30, 126, 'Sahraoui', 50, INK, 700)
    body += text(32, 180, 'Industrial AI', 30, '#1E40AF', 700)
    body += text(32, 217, 'Computer Vision · Machine Learning', 21, '#1E40AF', 500)
    body += text(32, 252, 'AI & Data Science Engineering Student', 20, MUTED)
    body += '<path d="M32 279h456" stroke="#BFDBFE"/>'
    body += text(32, 319, 'INDIA · ENSAM Rabat · Morocco', 20, INK, 600)
    body += text(32, 363, 'Seeking a 2-month PFA internship', 19, MUTED)
    write('assets/profile-banner-mobile.svg', svg(520, 400, body, 'Saad Sahraoui — Industrial AI focus, mobile profile banner'))


def build_assets():
    for name in [*PATHS,'github','linkedin','kaggle']:
        write(f'assets/icons/{name}.svg',svg(28,28,icon(name,2,2,24),name,True))
    for name,label,symbol,width in [('resume','Resume','resume',132),('portfolio','Portfolio','portfolio',140),('github','GitHub','github',130),('linkedin','LinkedIn','linkedin',142),('kaggle','Kaggle','kaggle',132),('email','Email','email',120)]:
        button(name,label,symbol,width)
    button('view-cv','VIEW MY CV','resume',202,True)
    button('download-cv','DOWNLOAD MY CV','download',236,True,'#1E40AF')
    build_profile_banners()
    for key,title,items in CATEGORIES:
        items=[label for label in items if label in LOGOS]
        height=50+64*((len(items)+2)//3)
        if key=='business-intelligence':
            height=178
        body=text(16,29,title,18,INK,650)
        for index,label in enumerate(items):
            x,y=70+index%3*140,48+index//3*64
            if key=='business-intelligence':
                y+=(height-114)//2
            if len(items)<3:
                x=420*(index+1)/(len(items)+1)
            if label in LOGOS:
                body+=brand(LOGOS[label],x-15,y,30,key+str(index))
                body+=text(x,y+49,label,16,INK,500,'text-anchor="middle"')
            else:
                size=13 if len(label)>15 else 15
                body+=text(x,y+25,label,size,'#1E40AF',500,'text-anchor="middle"')
        write(f'assets/tech-stack/{key}.svg',svg(420,height,body,title))
    for index in range(0,len(CATEGORIES),2):
        cards=[ET.parse(ASSETS/'tech-stack'/f'{key}.svg').getroot() for key,_,_ in CATEGORIES[index:index+2]]
        heights=[int(card.attrib['height']) for card in cards]
        label=' / '.join(title for _,title,_ in CATEGORIES[index:index+2])
        for mobile in (False,True):
            body=''
            for offset,card in enumerate(cards):
                node=deepcopy(card)
                node.set('x',str(0 if mobile else offset*436))
                node.set('y',str(heights[0]+16 if mobile and offset else 0))
                body+=ET.tostring(node,encoding='unicode')
            width,height=(420,sum(heights)+16) if mobile else (856,max(heights))
            suffix='-mobile' if mobile else ''
            write(f'assets/tech-stack/row-{index//2+1}{suffix}.svg',svg(width,height,body,label,False))
    certificate=b64encode((ASSETS/'certifications/datacamp-preview.png').read_bytes()).decode('ascii')
    for mobile in (False,True):
        width,height=(420,438) if mobile else (900,176)
        body=brand('datacamp.svg',22,24,36,'cert')
        body+=text(72,46,'DataCamp · Statement of Accomplishment',15,'#1E40AF',600)
        if mobile:
            body+=text(24,96,'Supervised Learning',25,INK,650)+text(24,130,'with scikit-learn',25,INK,650)
            body+=text(24,175,'Completed 14 November 2026',17,MUTED)+text(24,205,'4 hours · Python · scikit-learn',17,MUTED)
            body+=text(24,241,'Course completion · Saad Sahraoui',15,'#1E40AF')
            body+=f'<image x="90" y="266" width="240" height="157" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{certificate}"/>'
        else:
            body+=text(24,96,'Supervised Learning with scikit-learn',26,INK,650)
            body+=text(24,133,'Completed 14 November 2026 · 4 hours · Python / scikit-learn',17,MUTED)
            body+=text(24,158,'Course completion awarded to Saad Sahraoui',14,'#1E40AF')
            body+=f'<image x="650" y="14" width="226" height="148" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{certificate}"/>'
        write('assets/certifications/datacamp'+('-mobile' if mobile else '')+'.svg',svg(width,height,body,'DataCamp — Supervised Learning with scikit-learn, completed 14 November 2026, 4 hours'))


def image(path, alt, width):
    return f'<img src="./assets/{path}" width="{width}" alt="{escape(alt,quote=True)}">'


def resources(entries):
    return ' &nbsp; · &nbsp; '.join(f'<a href="{escape(url,quote=True)}">{image("icons/"+symbol+".svg", "", 20)} {escape(label)}</a>' for symbol,label,url in entries)


def logo_line(labels):
    parts=[]
    for label in labels:
        if label in LOGOS:
            parts.append(f'<img src="./assets/tech-logos/{LOGOS[label]}" width="28" height="28" alt="{escape(label)}" title="{escape(label)}">')
    return '<p>'+' &nbsp; '.join(parts)+'</p>\n\n'+'**Technologies:** '+', '.join(labels)+'.'


def contact_bar():
    entries=[('resume','Resume PDF','https://github.com/saadshr/saadshr/blob/main/saad_sahraoui_cv.pdf'),('portfolio','Portfolio','https://saadshr.github.io/'),('github','GitHub','https://github.com/saadshr'),('linkedin','LinkedIn','https://www.linkedin.com/in/saad-sahraoui/'),('kaggle','Kaggle','https://www.kaggle.com/saadsahraoui'),('email','Email','mailto:saad20azmm@gmail.com')]
    return '\n'.join(f'<a href="{url}">{image("buttons/"+key+".svg",label,{"resume":132,"portfolio":140,"github":130,"linkedin":142,"kaggle":132,"email":120}[key])}</a>' for key,label,url in entries)


def build_readme():
    projects=json.loads((AUDIT/'projects.json').read_text(encoding='utf-8'))
    about = '''I’m an engineering student based in **Rabat, Morocco**, studying AI and data science at **ENSAM Rabat, Mohammed V University**. My INDIA program brings together Data Science, Artificial Intelligence and Digital Health. I’m focusing my work on **Industrial AI**, connecting **machine-failure detection**, **industrial computer vision** and **maintenance analytics**.

I prepare data, compare machine learning models, examine their limitations and build interfaces for exploring results. During my introductory computer-vision internship at **Eurostyle Systems in Tangier** (summer 2026, two months), I developed a prototype for gripper selection from images of injection-molded plastic parts.

I’m seeking **a two-month PFA internship** in **Industrial AI, Computer Vision or Industrial Data Science**.

**Languages:** Arabic (native), French (C1), English (B2). **Working approach:** problem solving, teamwork, autonomy and continuous learning, as described in my resume.'''
    content=f'''<div align="center">

<picture>
  <source media="(max-width: 600px)" srcset="./assets/profile-banner-mobile.svg">
  {image('profile-banner.svg','Saad Sahraoui — AI and Data Science Engineering Student at ENSAM Rabat, focused on Industrial AI','100%')}
</picture>

# Hi, I'm Saad Sahraoui

**Artificial Intelligence & Data Science Engineering Student · ENSAM Rabat**

**Focused on Industrial AI · Computer Vision · Machine Learning**

I build machine learning prototypes, computer vision applications and maintenance dashboards around industrial problems.

{contact_bar()}

**[About Me](#about-me) &nbsp; / &nbsp; [Selected Work](#featured-projects) &nbsp; / &nbsp; [Technical Skills](#tech-stack) &nbsp; / &nbsp; [Activity](#github-activity) &nbsp; / &nbsp; [Contact](#lets-connect)**

</div>

## About Me

{about}

## Featured Projects

My industrial projects lead this selection from my [portfolio](https://saadshr.github.io/), followed by broader work in AI, data, software and networks.

| Project | Description | Technologies | Resources |
| :--- | :--- | :--- | :--- |
'''
    for p in projects:
        tech=', '.join(p['technologies'])
        table_resources = p['resources'][:p.get('table_resource_count', 3)]
        links=' · '.join(f'[{label}]({url})' for _,label,url in table_resources)
        content+=f'| **{p["title"]}** | {p["summary"]} | {tech} | {links} |\n'
    for p in projects:
        content+=f'\n### {p["title"]}\n\n{p["description"]}\n\n{resources(p["resources"])}\n\n{logo_line(p["technologies"])}\n'
    content+='''
## Tech Stack

Project-backed tools and academic exposure, grouped by engineering discipline. The gallery displays technologies with verified brand logos; methods and concepts are described in the project text.

'''
    for index in range(0,len(CATEGORIES),2):
        row=index//2+1
        alt='; '.join(title+': '+', '.join(label for label in items if label in LOGOS) for _,title,items in CATEGORIES[index:index+2])
        content+=f'<picture>\n<source media="(max-width: 600px)" srcset="./assets/tech-stack/row-{row}-mobile.svg">\n{image(f"tech-stack/row-{row}.svg",alt,"100%")}\n</picture>\n\n'
    content+='''

**Scope:** The project descriptions identify the tools used in each implementation. Java/C++ are academic-profile exposure; MongoDB, Oracle PL/SQL, Docker, Linux and Angular are CV-listed; Cassandra comes from earlier academic data-engineering work. Additional CV-listed methods: Agile, UML, object-oriented programming and MVC. **Continued learning:** model evaluation, computer vision and reproducible ML applications.

**Methods:** supervised and unsupervised learning, classification, regression, clustering, feature engineering, model evaluation, PCA, SMOTE and feed-forward neural networks.

## Certifications

<a href="https://saadshr.github.io/assets/certifications/datacamp-supervised-learning.pdf">
<picture>
  <source media="(max-width: 600px)" srcset="./assets/certifications/datacamp-mobile.svg">
  <img src="./assets/certifications/datacamp.svg" width="900" alt="DataCamp: Supervised Learning with scikit-learn. Completed 14 November 2026, 4 hours. Statement of accomplishment awarded to Saad Sahraoui.">
</picture>
</a>

**Provider:** DataCamp · **Course:** Supervised Learning with scikit-learn · **Completed:** 14 November 2026 · **Duration:** 4 hours.

Coursework in building and evaluating supervised models in Python: k-nearest neighbors, linear and logistic regression, train/test splits, cross-validation, classification metrics, ROC-AUC, hyperparameter search, preprocessing and pipelines. This is a course statement of accomplishment.

'''
    content+=resources([('external-link','Official course and syllabus','https://www.datacamp.com/courses/supervised-learning-with-scikit-learn'),('report','View statement PDF','https://saadshr.github.io/assets/certifications/datacamp-supervised-learning.pdf')])+'\n\n'+logo_line(['Python','scikit-learn'])
    content+='''

## GitHub Activity

<div align="center">

[![Profile views](https://komarev.com/ghpvc/?username=saadshr&label=Profile%20Views&color=2563EB&style=flat-square)](https://github.com/saadshr)
[![GitHub followers](https://img.shields.io/github/followers/saadshr?label=Followers&logo=github&color=2563EB&style=flat-square)](https://github.com/saadshr?tab=followers)

<img width="340" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=saadshr&amp;theme=github" alt="GitHub activity summary for saadshr">
<img width="340" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=saadshr&amp;theme=github" alt="Top languages by repository count for saadshr">

<img width="495" src="https://streak-stats.demolab.com/?user=saadshr&amp;theme=default&amp;disable_animations=true&amp;background=F4F8FF&amp;border=DBEAFE&amp;stroke=DBEAFE&amp;ring=2563EB&amp;fire=0891B2&amp;currStreakNum=172554&amp;sideNums=172554&amp;currStreakLabel=1E40AF&amp;sideLabels=1E40AF&amp;dates=475569" alt="GitHub contribution streak for saadshr">

</div>

<sub>Views: Komarev. Summary and languages: GitHub Profile Summary Cards. Contribution streak: GitHub Readme Streak Stats.</sub>

[GitHub profile and contributions](https://github.com/saadshr) · [Public repositories](https://github.com/saadshr?tab=repositories)

### GitHub Trophies

<div align="center">

[![GitHub trophies for saadshr, light flat theme](https://trophy.ryglcloud.net/?username=saadshr&theme=flat&no-frame=true&column=4&margin-w=10&margin-h=10)](https://github.com/ryo-ma/github-profile-trophy)

</div>

## Resume & Professional Profile

My resume covers my engineering education, technical skills, and selected projects for PFA and PFE internship opportunities.

<a href="https://github.com/saadshr/saadshr/blob/main/saad_sahraoui_cv.pdf"><img src="./assets/buttons/view-cv.svg" width="202" alt="VIEW MY CV — open PDF in GitHub's file viewer"></a>
<a href="https://github.com/saadshr/saadshr/raw/refs/heads/main/saad_sahraoui_cv.pdf"><img src="./assets/buttons/download-cv.svg" width="236" alt="DOWNLOAD MY CV — direct PDF download"></a>

### Random Dev Quote

<div align="center">

[![Random Dev Quote, light theme](https://quotes-github-readme.vercel.app/api?type=horizontal&theme=light)](https://github.com/PiyushSuthar/github-readme-quotes)

</div>

### Contribution Activity

<div align="center">

<img src="./assets/contribution-snake.svg" alt="Animated snake moving through Saad Sahraoui's GitHub contribution graph, light version" width="100%">

</div>

<sub>Generated from my GitHub contributions and refreshed daily with [Platane/snk](https://github.com/Platane/snk).</sub>

## Let’s Connect

'''
    content+=contact_bar()+'\n'
    write('README.md',content)


def preview():
    from markdown_it import MarkdownIt
    parser=MarkdownIt('commonmark',{'html':True}).enable('table')
    rendered=parser.render((ROOT/'README.md').read_text(encoding='utf-8'))
    rendered=rendered.replace('src="./assets/','src="/assets/').replace('srcset="./assets/','srcset="/assets/')
    def heading(m):
        plain=re.sub('<[^>]+>','',m[2]).lower()
        slug=''.join(c for c in plain if c.isalnum() or c in '-_ ').replace(' ','-')
        return f'<h{m[1]} id="{slug}">{m[2]}</h{m[1]}>'
    rendered=re.sub(r'<h([1-6])>(.*?)</h\1>',heading,rendered)
    css='''*{box-sizing:border-box}body{margin:0;background:white;color:#1f2328;font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}.markdown-body{max-width:1012px;margin:24px auto;padding:32px;border:1px solid #d1d9e0;border-radius:8px;overflow-wrap:break-word}h1,h2{border-bottom:1px solid #d1d9e0;padding-bottom:.3em}h1{font-size:2em}h2{font-size:1.5em;margin-top:32px}h3{font-size:1.25em;margin-top:24px}a{color:#0969da;text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid #2563eb;outline-offset:3px}img{max-width:100%;height:auto;vertical-align:middle}p,ul,ol,table{margin:0 0 16px}table{border-collapse:collapse;display:block;max-width:100%;overflow:auto}th,td{padding:6px 13px;border:1px solid #d1d9e0}tr:nth-child(2n){background:#f6f8fa}sub{font-size:12px}code{background:#f4f8ff;padding:.15em .3em}@media(max-width:767px){.markdown-body{margin:0;padding:16px;border:0}}'''
    write('docs/profile-correction/preview.html','<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Saad Sahraoui — Profile preview</title><style>'+css+'</style></head><body><article class="markdown-body">'+rendered+'</article></body></html>')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--preview',action='store_true')
    args=cli.parse_args()
    build_assets()
    build_readme()
    if args.preview:
        preview()

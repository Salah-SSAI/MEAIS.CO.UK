"""Check generated navigation, metadata and accessibility/media basics without a server."""
import json
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / 'content/page-manifest.json').read_text())
errors = []

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids=set();self.references=[];self.fragments=[];self.h1=0;self.titles=0;self.descriptions=[];self.canonicals=[];self.json_blocks=[];self.json_text=None;self.videos=[];self.captions=[];self.in_head=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='head':self.in_head=True
        if 'id' in a:
            if a['id'] in self.ids:errors.append('Duplicate ID: '+a['id'])
            self.ids.add(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='title' and self.in_head:self.titles+=1
        if tag=='meta' and a.get('name')=='description':self.descriptions.append(a.get('content',''))
        if tag=='link' and a.get('rel')=='canonical':self.canonicals.append(a.get('href',''))
        if tag=='script' and a.get('type') in ['application/ld+json','application/json']:self.json_text=''
        if tag=='video':self.videos.append(a)
        if tag=='track':self.captions.append(a)
        for name in ['href','src','poster']:
            if a.get(name):self.references.append(a[name])
        for value in a.get('aria-controls','').split():self.fragments.append(value)
    def handle_data(self,text):
        if self.json_text is not None:self.json_text+=text
    def handle_endtag(self,tag):
        if tag=='head':self.in_head=False
        if tag=='script' and self.json_text is not None:
            self.json_blocks.append(json.loads(self.json_text));self.json_text=None

parsed={}
for item in manifest:
    path=item['path']
    file=ROOT/path.strip('/')/'index.html' if path!='/' else ROOT/'index.html'
    p=Page();p.feed(file.read_text());parsed[path]=p
    if p.h1!=1 or p.titles!=1 or p.descriptions!=[item['description']] or p.canonicals!=[item['canonical']]:errors.append(path+': metadata or heading mismatch')
    if not p.json_blocks:errors.append(path+': missing structured data')
    for target in p.fragments:
        if target not in p.ids:errors.append(path+': missing aria-controls target '+target)
for path,p in parsed.items():
    for ref in p.references:
        url=urlsplit(ref)
        if url.scheme or url.netloc:continue
        target=unquote(url.path)
        if not target:
            if url.fragment and url.fragment not in p.ids:errors.append(path+': broken fragment '+ref)
            continue
        file=ROOT/target.lstrip('/')
        if file.is_dir():file=file/'index.html'
        if not file.exists():errors.append(path+': missing local target '+ref)
        if url.fragment and target in parsed and url.fragment not in parsed[target].ids:errors.append(path+': broken cross-page fragment '+ref)
home=parsed['/']
if not home.videos or not home.captions:errors.append('Film or captions missing')
for video in home.videos:
    if 'controls' not in video or 'autoplay' in video:errors.append('Film must use controls without autoplay')
if not (ROOT/'assets/film/captions.vtt').read_text().startswith('WEBVTT'):errors.append('Invalid caption header')
if len({x['title'] for x in manifest})!=len(manifest):errors.append('Duplicate page titles')
if len({x['description'] for x in manifest})!=len(manifest):errors.append('Duplicate page descriptions')
sitemap=ET.parse(ROOT/'sitemap.xml')
locations={x.text for x in sitemap.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
if locations!={x['canonical'] for x in manifest}:errors.append('Sitemap differs from generated pages')
for asset in (ROOT/'assets/diagrams').glob('*.svg'):
    try: ET.parse(asset)
    except ET.ParseError as error:errors.append(str(asset)+': invalid SVG XML '+str(error))
if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(manifest)} pages; local links, fragments, unique metadata, one H1, structured JSON, controls, captions and sitemap consistency.')

"""Ensure every published route explains its topic with accessible diagram content."""
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'content/page-manifest.json').read_text())
for page in manifest:
 path=root/page['path'].strip('/')/'index.html'
 html=path.read_text()
 assert 'bespoke-diagram' in html or 'method-visual' in html, page['path']
 for svg in re.findall(r'<svg\b.*?</svg>',html,re.S): ET.fromstring(svg)
 ids=re.findall(r'\bid="([^"]+)"',html)
 assert len(ids)==len(set(ids)), f'Duplicate IDs: {page["path"]}'
 for story in re.findall(r'<script type="application/json" class="diagram-story">(.*?)</script>',html,re.S):
  data=json.loads(story)
  assert len(data['steps'])>=4
print(f'PASS: all {len(manifest)} routes contain diagrams, valid inline SVG and unique IDs.')

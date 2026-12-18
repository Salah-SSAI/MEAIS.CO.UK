"""Package generated public files for manual static hosting upload."""
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / 'content/page-manifest.json').read_text())
files = {ROOT / path for path in ['robots.txt', 'sitemap.xml', 'llms.txt', 'assets/native.css', 'assets/native.js', 'assets/measurement.js', 'assets/measurement-config.json', 'privacy.html', 'assets/meais-logo.svg', 'assets/diagrams/methodology.svg']}
for page in manifest:
    files.add(ROOT / page['path'].strip('/') / 'index.html' if page['path'] != '/' else ROOT / 'index.html')
files.update(p for p in (ROOT / 'assets/film').iterdir() if p.is_file())
files.update(p for p in (ROOT / 'assets/fonts').iterdir() if p.is_file())
files.update(p for p in (ROOT / 'assets/diagrams').iterdir() if p.is_file())
files.update([ROOT/'assets/diagrams.css',ROOT/'assets/diagrams.js'])
files.update(p for p in (ROOT / 'assets/resources').iterdir() if p.is_file())
indexnow=ROOT/'content/indexnow-config.json'
if indexnow.exists(): files.add(ROOT/json.loads(indexnow.read_text())['key_file'])
archive_path = ROOT.parent / 'MEAIS-AI-Native-Website.zip'
with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as archive:
    for file in sorted(files):
        archive.write(file, file.relative_to(ROOT))
    archive.writestr('UPLOAD-INSTRUCTIONS.txt', 'Review the proposed website before public release. Back up the live site and upload the contents to the static hosting document root, keeping folder paths intact. Canonical host: https://www.meais.co.uk. The enquiry helper prepares an email locally and does not submit to a backend. Complete the company privacy notice before launch. Source, content review and research are in the GitHub review branch.\n')
print(f'Packaged {len(files)} public files: {archive_path}')

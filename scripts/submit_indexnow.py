"""Notify IndexNow of published URLs after verifying the site's ownership file."""
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
config=json.loads((ROOT/'content/indexnow-config.json').read_text())
key=(ROOT/config['key_file']).read_text().strip()
location='https://'+config['host']+'/'+config['key_file']
with urllib.request.urlopen(location,timeout=20) as response:
    if response.read().decode().strip()!=key:
        raise SystemExit('The deployed ownership file does not match. No URLs were submitted.')
urls=[item['canonical'] for item in json.loads((ROOT/'content/page-manifest.json').read_text())]
urls.append('https://'+config['host']+'/assets/resources/ai-setup-checklist.pdf')
payload=json.dumps({'host':config['host'],'key':key,'keyLocation':location,'urlList':urls}).encode()
request=urllib.request.Request('https://api.indexnow.org/indexnow',data=payload,headers={'Content-Type':'application/json; charset=utf-8'},method='POST')
try:
    with urllib.request.urlopen(request,timeout=30) as response:
        meaning = 'Submission accepted; ownership validation is pending. This does not establish indexing or visits.' if response.status == 202 else 'Submission received; this does not establish crawling, indexing, ranking or visits.'
        result={'checked_at':datetime.now(timezone.utc).isoformat(),'status':response.status,'urls_submitted':len(urls),'meaning':meaning}
except urllib.error.HTTPError as error:
    result={'checked_at':datetime.now(timezone.utc).isoformat(),'status':error.code,'urls_submitted':0,'error':error.read().decode(errors='replace')[:1000]}
(ROOT/'docs/indexnow-submission.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))

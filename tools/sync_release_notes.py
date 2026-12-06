from pathlib import Path
import json,hashlib,csv,io
root=Path(__file__).resolve().parents[1];docs=root/'docs'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def write(p,data):p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
history=json.loads((docs/'release_history.json').read_text(encoding='utf-8'));p=docs/'release.js'
data=json.loads(p.read_text(encoding='utf-8').strip()[len('window.C12_RELEASE='):-1]);assert history[0]['version']==data['release']['version'];data['history']=history
p.write_text('window.C12_RELEASE='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
(root/'CHANGELOG.md').write_bytes((docs/'CHANGELOG.md').read_bytes())
# Refresh the application manifest before its inventory entry; preserve the allowlist.
manifest=docs/'RELEASE_MANIFEST.json';entries=json.loads(manifest.read_text(encoding='utf-8'))
for n in entries:entries[n]={'sha256':sha(docs/n),'bytes':(docs/n).stat().st_size}
write(manifest,entries)
table=root/'rights/FILES.csv';rows=list(csv.DictReader(table.open(encoding='utf-8')))
for row in rows:
 p=root/row['path'];digest=sha(p)
 if row['sha256']!=digest:
  h=hashlib.sha1(f'blob {p.stat().st_size}\0'.encode())
  with p.open('rb') as f:
   for b in iter(lambda:f.read(1048576),b''):h.update(b)
  row['git_blob']=h.hexdigest()
 row['sha256']=digest;row['bytes']=p.stat().st_size
with table.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
status=json.loads((root/'rights/STATUS.json').read_text());status['inventory_sha256']=sha(table);write(root/'rights/STATUS.json',status)
for base,name in [(root,'PUBLICATION_MANIFEST.json')]:
 p=base/name;m=json.loads(p.read_text(encoding='utf-8'));entries=m['files'] if name=='PUBLICATION_MANIFEST.json' else m
 for n in entries:entries[n]={'sha256':sha(base/n),'bytes':(base/n).stat().st_size}
 write(p,m)
print('Synchronized bilingual visible Updates, CHANGELOG and existing manifests; review data/rights scope separately')

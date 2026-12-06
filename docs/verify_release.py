from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parent
manifest=json.loads((root/'RELEASE_MANIFEST.json').read_text(encoding='utf-8'))
for name,item in manifest.items():
 p=root/name
 assert p.is_file() and p.stat().st_size==item['bytes'],name
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 assert h.hexdigest()==item['sha256'],name
print('PASS',len(manifest),'runtime files; external scientific availability requires the separate public HTTP receipt')

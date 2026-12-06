"""C16 local/staged integrity and preserved-route checks. No publication action."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess
ROOT=Path(__file__).resolve().parents[1]
def git(*args):return subprocess.check_output(['git','-c','safe.directory='+ROOT.as_posix(),'-C',str(ROOT),*args])
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--staged',action='store_true');ap.add_argument('--for-push',action='store_true');a=ap.parse_args()
 m=json.loads((ROOT/'PUBLICATION_MANIFEST.json').read_text(encoding='utf-8'));expected=set(m['files'])|{'PUBLICATION_MANIFEST.json'}
 assert git('remote','get-url','origin').decode().strip()==m['repository']
 actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.relative_to(ROOT).parts and p.name!='publication.local.json'}
 assert actual==expected,('Unexpected/missing files',actual^expected)
 staged={}
 if a.staged:
  for line in git('ls-files','--stage','-z').decode().split('\0'):
   if not line:continue
   meta,name=line.split('\t',1);mode,oid,stage=meta.split();assert stage=='0';staged[name]=oid
  assert set(staged)==expected,('Index not equal to allowlist',set(staged)^expected)
 for rel in sorted(expected):
  p=ROOT/rel;data=p.read_bytes()
  if rel!='PUBLICATION_MANIFEST.json':assert len(data)==m['files'][rel]['bytes'] and hashlib.sha256(data).hexdigest()==m['files'][rel]['sha256'],rel
  assert len(data)<50*1024**2 and not any(x in Path(rel).parts for x in ['node_modules','.env','__pycache__','Evidence','Work','Inputs']),rel
  assert p.suffix.lower() not in ['.sav','.dta'],rel
  if p.suffix in ['.js','.json','.md','.html','.py','.cff','.cjs']:
   assert not re.search(rb'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|hf_[A-Za-z0-9]{25,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)',data),rel
  if a.staged:assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==staged[rel],('Staged bytes differ',rel)
 cfg=json.loads((ROOT/'docs/vercel.json').read_text(encoding='utf-8'));routes=cfg.get('redirects',[])
 assert len(routes)+len(cfg.get('headers',[]))<=2048
 inventory=json.loads((ROOT/'docs/DOWNLOAD_MANIFEST_v1.1.1.json').read_text(encoding='utf-8'))
 preserved={r for x in inventory['assets'] if x['classification']!='runtime-required' for r in x['original_public_routes']}
 deleted=git('diff','--name-only','--diff-filter=D',*(['--cached'] if a.staged else []),'HEAD','--','docs').decode().splitlines()
 for rel in deleted:
  route='/'+rel.removeprefix('docs/');assert route in preserved,('Unpreserved deletion',rel)
  assert any(route==r['source'] or r['source'].endswith('/:file') and route.rsplit('/',1)[0]==r['source'][:-6] for r in routes),('Missing compatible route',route)
 from check_updates import validate
 validate(lambda n:(ROOT/n).read_text(encoding='utf-8'))
 if a.for_push:
  assert inventory['publication_status']=='PUBLIC_ASSETS_VERIFIED','External scientific assets are still pending actual anonymous verification; do not switch production.'
 print('PASS C16 allowlist, runtime integrity, bilingual Updates and preserved download routes:',len(expected),'files. External availability is a separate measured check.')
if __name__=='__main__':main()

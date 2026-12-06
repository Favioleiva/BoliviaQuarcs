"""Validate complete working/staged application and, separately, actual publication prerequisites."""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
GIT=['git','-c','safe.directory='+ROOT.as_posix(),'-C',str(ROOT)]
def git(*args):return subprocess.check_output(GIT+list(args))
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def permission_check():
 path=os.environ.get('BOLIVIA_PUBLICATION_APPROVAL','')
 assert path and Path(path).is_file(),'T20 BLOCKED: supply the documented local permission/hosting record; no public push is permitted yet'
 d=json.loads(Path(path).read_text(encoding='utf-8-sig'))
 assert d.get('rights_status')=='DOCUMENTED' and d.get('supervisor_redistribution_authorization') is True,'T20 BLOCKED: applicable rights and supervisor release authorization are not documented'
 assert d.get('covers_SDSN_geometry_and_derivatives') is True,'Permission must cover applicable geometry and derivative scope'
 assert d.get('authorization_record') and Path(d['authorization_record']).is_file(),'Missing actual supervisor authorization record'
 evidence=d.get('evidence_files',[]);assert evidence,'Missing written source-rights evidence'
 for item in evidence:assert Path(item['path']).is_file() and sha(Path(item['path']))==item['sha256'],'Permission evidence missing or changed'
 for key in ['vercel_root_directory_verified','vercel_lfs_enabled_verified','github_lfs_capacity_verified']:assert d.get(key) is True,'Hosting prerequisite not verified: '+key
 print('Documented human/source evidence and hosting prerequisites supplied; this check is not a legal determination')
def main():
 p=argparse.ArgumentParser();p.add_argument('--staged',action='store_true');p.add_argument('--for-push',action='store_true');args=p.parse_args()
 m=json.loads((ROOT/'PUBLICATION_MANIFEST.json').read_text(encoding='utf-8'))
 assert git('remote','get-url','origin').decode().strip()==m['repository']
 assert git('branch','--show-current').decode().strip()=='main'
 expected=set(m['files'])|{'PUBLICATION_MANIFEST.json'}
 paths=git('ls-files','-z').decode().split('\0')[:-1] if args.staged else [f.relative_to(ROOT).as_posix() for f in ROOT.rglob('*') if f.is_file() and '.git' not in f.relative_to(ROOT).parts and f.name!='publication.local.json']
 assert set(paths)==expected,('Missing/unexpected publication files',set(paths)^expected)
 large={x['path']:x for x in m['lfs_files']};cache={}
 for n,v in m['files'].items():
  f=ROOT/n;assert f.is_file() and f.stat().st_size==v['bytes'],n
  stat=f.stat();key=(stat.st_dev,stat.st_ino)
  if key not in cache:cache[key]=sha(f)
  assert cache[key]==v['sha256'],n
  assert not any(x in Path(n).parts for x in ['node_modules','.env','__pycache__','Evidence','Work']),n
  assert f.suffix.lower() not in ['.sav','.dta'],n
  if args.staged:
   data=git('show',':'+n)
   if n in large:
    x=large[n];expected_pointer=f'version https://git-lfs.github.com/spec/v1\noid sha256:{x["oid"]}\nsize {x["bytes"]}\n'.encode()
    assert data==expected_pointer,('Missing/wrong LFS pointer',n)
    obj=ROOT/'.git/lfs/objects'/x['oid'][:2]/x['oid'][2:4]/x['oid'];assert obj.is_file() and sha(obj)==x['oid'],n
   else:assert len(data)<50*1024**2 and hashlib.sha256(data).hexdigest()==v['sha256'],n
  elif n not in large:assert f.stat().st_size<50*1024**2,n
  if f.suffix in ['.js','.json','.md','.html','.py','.cff','.cjs'] and f.stat().st_size<5*1024**2:
   data=f.read_bytes();assert not re.search(rb'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|hf_[A-Za-z0-9]{25,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)',data),n
 assert not git('diff','--name-only','--diff-filter=D','HEAD','--','docs').decode().strip(),'Previously published docs paths must not disappear'
 if args.staged:assert not git('diff','--cached','--name-only','--diff-filter=D','HEAD','--','docs').decode().strip()
 assert (ROOT/'docs/PanelAMC/index.html').exists() and (ROOT/'docs/Panel339/index.html').exists() and (ROOT/'docs/Panel343/index.html').exists()
 if args.for_push:permission_check()
 print('PASS complete publication files:',len(paths),'including',len(large),'LFS payloads; T20 permission is a separate requirement')
if __name__=='__main__':main()

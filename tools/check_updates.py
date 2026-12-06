"""Verify visible bilingual notes and prevent a push with stale release history."""
from pathlib import Path
import json,subprocess,sys,argparse
ROOT=Path(__file__).resolve().parents[1]
GIT=['git','-c','safe.directory='+ROOT.as_posix(),'-C',str(ROOT)]
def git(*args):return subprocess.check_output(GIT+list(args)).decode('utf-8')
def validate(reader):
 history=json.loads(reader('docs/release_history.json'))
 payload=reader('docs/release.js').strip()
 assert payload.startswith('window.C12_RELEASE=') and payload.endswith(';'),'Invalid docs/release.js'
 data=json.loads(payload[len('window.C12_RELEASE='):-1])
 assert data['history']==history,'Run tools/sync_release_notes.py: embedded notes are stale'
 assert history and history[0]['version']==data['release']['version'],'Current version missing from Updates'
 for h in history:
  assert h['date'] and h['title_es'].strip() and h['title_en'].strip()
  assert h['changes_es'] and len(h['changes_es'])==len(h['changes_en'])
  assert all(isinstance(s,str) and s.strip() for lang in ['es','en'] for s in h['changes_'+lang])
 assert 'v'+data['release']['version'] in reader('CHANGELOG.md'),'Version missing from CHANGELOG'
 assert 'c12UpdatesOpen' in reader('docs/c12-version.js'),'Updates control missing'
def validate_outgoing(local_sha,remote_sha):
 reader=lambda n:git('show',local_sha+':'+n)
 validate(reader)
 baseline=remote_sha
 if baseline=='0'*40:
  baseline=json.loads(reader('PUBLICATION_MANIFEST.json'))['verified_base_commit']
 changes=set(git('diff','--name-only',baseline,local_sha).splitlines())
 if changes:
  assert {'docs/release_history.json','docs/release.js','CHANGELOG.md'}<=changes,'Push blocked: update bilingual Updates, regenerate docs/release.js and update CHANGELOG for this delivery'
  try:previous=json.loads(git('show',baseline+':docs/release_history.json'))
  except subprocess.CalledProcessError:previous=[]
  current=json.loads(reader('docs/release_history.json'))
  assert not previous or any(current[0][k]!=previous[0].get(k) for k in ['title_es','title_en','changes_es','changes_en']),'Push blocked: explain actual changes in both languages; a date-only edit is insufficient'
def main():
 p=argparse.ArgumentParser();p.add_argument('--pre-push',action='store_true');p.add_argument('--staged',action='store_true');args=p.parse_args()
 if args.pre_push:
  for line in sys.stdin:
   local_ref,local_sha,remote_ref,remote_sha=line.split()
   if local_sha=='0'*40:continue
   validate_outgoing(local_sha,remote_sha)
 else:validate((lambda n:git('show',':'+n)) if args.staged else (lambda n:(ROOT/n).read_text(encoding='utf-8')))
 print('PASS: bilingual Updates, version and CHANGELOG synchronized')
if __name__=='__main__':main()

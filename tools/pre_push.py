"""Actual Git pre-push hook: permission first, then notes, then Git LFS upload."""
from pathlib import Path
import subprocess,sys
from verify_publication import permission_check,ROOT,GIT
def main():
 lines=sys.stdin.read();permission_check()
 subprocess.run([sys.executable,'-B',str(ROOT/'tools/verify_publication.py'),'--for-push'],check=True)
 assert not subprocess.check_output(GIT+['status','--porcelain']).strip(),'Commit reviewed changes before pushing'
 from check_updates import validate_outgoing
 for line in lines.splitlines():
  local_ref,local_sha,remote_ref,remote_sha=line.split()
  if local_sha=='0'*40:raise RuntimeError('Remote ref deletion is outside this publication procedure')
  validate_outgoing(local_sha,remote_sha)
 subprocess.run(GIT+['lfs','pre-push',*sys.argv[1:]],input=lines,text=True,check=True)
if __name__=='__main__':main()

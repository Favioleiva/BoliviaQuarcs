"""Technical pre-push checks; the human alone performs staging/publication."""
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
lines=sys.stdin.read().splitlines()
for line in lines:
 local_ref,local_sha,remote_ref,remote_sha=line.split()
 if local_sha=='0'*40:raise RuntimeError('Remote deletion is outside the C16 release procedure')
 production=remote_ref in ['refs/heads/main','refs/tags/v1.1.1']
 subprocess.run([sys.executable,'-B',str(ROOT/'tools/verify_publication.py'),'--staged']+(['--for-push'] if production else []),check=True)
 from check_updates import validate_outgoing
 validate_outgoing(local_sha,remote_sha)

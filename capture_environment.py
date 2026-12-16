"""Capture the current runtime; this does not reconstruct the training environment."""
import argparse, datetime, importlib.metadata, json, platform, subprocess, sys
from pathlib import Path

def main():
    p=argparse.ArgumentParser(); p.add_argument('--output',type=Path,required=True); a=p.parse_args()
    data={'captured_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'python':sys.version,'platform':platform.platform(),
          'packages':sorted([{'name':d.metadata.get('Name','unknown'),'version':d.version} for d in importlib.metadata.distributions()],key=lambda x:x['name'].lower())}
    try:
        proc=subprocess.run(['nvidia-smi','--query-gpu=name,driver_version','--format=csv,noheader'],capture_output=True,text=True,timeout=10)
        data['gpu_summary']=proc.stdout.strip() if proc.returncode==0 else 'Unavailable'
    except (OSError,subprocess.TimeoutExpired): data['gpu_summary']='Unavailable'
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__': main()

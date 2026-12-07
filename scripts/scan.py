"""Read-only heuristic scanner. Reports locations, never matched values."""
import argparse, json, re, os
from pathlib import Path
RULES = {
    'private-key-marker': re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----'),
    'aws-key-like': re.compile(r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b'),
    'github-token-like': re.compile(r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b'),
    'hardcoded-secret-like': re.compile(r"(?i)\b(?:api[_-]?key|password|secret|token)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]"),
}
SKIP={'.git','node_modules','vendor','.venv','venv','dist','build','__pycache__'}
def scan(root):
    findings=[]
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:]=sorted(d for d in dirs if d not in SKIP and not (Path(base)/d).is_symlink())
        for name in sorted(files):
            f=Path(base)/name
            if f.is_symlink() or name.startswith('.env') or f.suffix.lower() in {'.pem','.key','.p12'}: continue
            try:
                if f.stat().st_size>1000000: continue
                data=f.read_bytes()
                if b'\x00' in data: continue
                for i,line in enumerate(data.decode('utf-8').splitlines(),1):
                    for rule,pattern in RULES.items():
                        if pattern.search(line): findings.append({'file':str(f.relative_to(root)), 'line':i,'rule':rule,'status':'needs verification'})
            except (OSError,UnicodeError): continue
    return findings
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('root',type=Path); args=parser.parse_args()
    if not args.root.is_dir(): parser.error('root must be a directory')
    print(json.dumps({'findings':scan(args.root),'limitations':'Heuristic only; skips env files, key files, binary files, symlinks, large files and vendor directories.'},indent=2))


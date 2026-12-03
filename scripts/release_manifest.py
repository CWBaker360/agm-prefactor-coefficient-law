"""Generate the manifest from staged blobs or verify the committed tree."""
import argparse
import hashlib
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--generate', action='store_true')
    args = parser.parse_args()
    names = git('ls-files', '-z') if args.generate else git('ls-tree','-r','--name-only','-z','HEAD')
    files = sorted(set(names.decode('utf-8').rstrip('\0').split('\0')) - {'SHA256SUMS.txt'})
    prefix = ':' if args.generate else 'HEAD:'
    data = ''.join(hashlib.sha256(git('show',prefix+p)).hexdigest()+'  '+p+'\n' for p in files).encode('utf-8')
    if args.generate:
        (ROOT/'SHA256SUMS.txt').write_bytes(data)
    else:
        assert git('show','HEAD:SHA256SUMS.txt') == data, 'Manifest mismatch or incomplete coverage'
    print('PASS: '+('Generated' if args.generate else 'Verified')+f' manifest for {len(files)} payload files')

if __name__ == '__main__':
    main()

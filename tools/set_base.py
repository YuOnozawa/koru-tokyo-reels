"""Change the public site address everywhere it is written.
usage: python3 tools/set_base.py withkoru.github.io/koru-tokyo-reels [--write]
Without --write it only counts. Review the diff, then rebuild with tools/build_shop_pages.py and tools/build_issues.py."""
import subprocess, sys
OLD = 'yuonozawa.github.io/koru-tokyo-reels'
new, write = sys.argv[1].strip('/'), '--write' in sys.argv
files = subprocess.run(['git', 'ls-files', 'site', 'scripts', 'tools', 'state/follows.json'], capture_output=True, text=True, check=True).stdout.split('\n')
n = hits = 0
for f in filter(None, files):
    if f == 'tools/set_base.py': continue
    try: t = open(f, encoding='utf8', newline='').read()
    except (UnicodeDecodeError, FileNotFoundError): continue
    c = t.count(OLD)
    if c:
        n += 1; hits += c
        if write: open(f, 'w', encoding='utf8', newline='').write(t.replace(OLD, new))
print(f'{hits} links in {n} files', 'changed' if write else '(dry run)')

# Usage: C:\Python313\python.exe -I redact_page_keys.py FOLDER [--dry-run]
# Blanks out public API keys inside saved web pages (.html and .txt) under FOLDER, so that no
# key value is kept in this project. The rest of each page is left as it was (the pages are
# evidence for the research). Prints how many keys were blanked per file, and a total.
import re
import sys
from pathlib import Path

PATTERNS = [
    # apiKey="...", "api_key": "...", apikey=..., api-key: ...
    (re.compile(r'(?i)(api[_-]?key["\'\s]*[:=]\s*["\']?)([A-Za-z0-9_\-]{20,})'), r'\1(removed)'),
    # Google API keys anywhere
    (re.compile(r'AIza[0-9A-Za-z_\-]{35}'), '(removed-google-key)'),
]


def main():
    if len(sys.argv) < 2:
        print(__doc__ or 'usage: redact_page_keys.py FOLDER [--dry-run]')
        sys.exit(2)
    folder = Path(sys.argv[1])
    dry = '--dry-run' in sys.argv[2:]
    total = 0
    files = 0
    for path in sorted(folder.rglob('*')):
        if path.suffix.lower() not in ('.html', '.txt') or not path.is_file():
            continue
        text = path.read_text(encoding='utf-8', errors='surrogateescape')
        count = 0
        for pattern, replacement in PATTERNS:
            text, n = pattern.subn(replacement, text)
            count += n
        if count:
            files += 1
            total += count
            print(f'{count:4d}  {path.relative_to(folder)}')
            if not dry:
                path.write_text(text, encoding='utf-8', errors='surrogateescape')
    print(f'{"would blank" if dry else "blanked"} {total} keys in {files} files')


if __name__ == '__main__':
    main()

# Usage: C:\Python313\python.exe -I verify_blocks.py TABLE_FILE BLOCK_FILE
# Checks that the block version keeps every table cell's text word for word (spaces and line
# breaks ignored), and that the text outside the tables is unchanged. Prints the result.
import re
import sys

SEPARATOR = re.compile(r'^\|(\s*:?-+:?\s*\|)+\s*$')


def norm(text):
    return re.sub(r'\s+', ' ', text).strip()


def main():
    old = open(sys.argv[1], encoding='utf-8').read().split('\n')
    new_text = norm(open(sys.argv[2], encoding='utf-8').read())
    cells_total = 0
    missing = []
    other_total = 0
    other_missing = []
    for n, line in enumerate(old, 1):
        if SEPARATOR.match(line):
            continue
        if line.startswith('|'):
            for cell in line.strip().strip('|').split('|'):
                c = norm(cell)
                if not c or c == '#':
                    continue
                cells_total += 1
                if c not in new_text:
                    missing.append(f'line {n}: {c[:100]}')
        elif line.strip():
            other_total += 1
            if norm(line) not in new_text:
                other_missing.append(f'line {n}: {line[:100]}')
    print(f'table cells checked: {cells_total}; missing in the new file: {len(missing)}')
    for m in missing[:20]:
        print('  MISSING', m)
    print(f'other lines checked: {other_total}; missing: {len(other_missing)}')
    for m in other_missing[:20]:
        print('  MISSING', m)


if __name__ == '__main__':
    main()

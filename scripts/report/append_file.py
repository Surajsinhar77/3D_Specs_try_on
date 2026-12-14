# Usage: C:\Python313\python.exe -I append_file.py TARGET ADDITION
# Appends the text of ADDITION to the end of TARGET (both UTF-8), with one blank line between,
# and prints the sizes before and after. Used to add the appendices to the main report.
import os
import sys


def main():
    target, addition = sys.argv[1], sys.argv[2]
    before = os.path.getsize(target)
    with open(target, encoding='utf-8') as f:
        text = f.read()
    with open(addition, encoding='utf-8') as f:
        extra = f.read()
    with open(target, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text.rstrip('\n') + '\n\n' + extra.strip('\n') + '\n')
    print(f'{target}: {before:,} -> {os.path.getsize(target):,} bytes')


if __name__ == '__main__':
    main()

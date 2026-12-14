# Usage: C:\Python313\python.exe -I add_appendix.py REPORT LETTER TITLE SOURCE_REL STATUS
# Appends one research file to the end of the report as "## Appendix LETTER. TITLE", word for word,
# with its own headings moved two levels down and a line saying how far it was checked, and adds
# the matching line to the appendix list (after the last "- Appendix X:" line). Tables are not
# converted here: run tables_to_blocks.py first if the file has any.
import os
import re
import sys


def main():
    report, letter, title, rel, status = sys.argv[1:6]
    root = os.path.dirname(os.path.abspath(report))
    root = os.path.dirname(root)  # report is in docs/
    with open(os.path.join(root, rel), encoding='utf-8') as f:
        source = f.read()
    if re.search(r'(?m)^\|.*\|\s*$', source):
        print('source has table lines; convert it first')
        sys.exit(1)
    lowered = re.sub(r'(?m)^(#{1,4}) ', lambda m: '#' * (len(m.group(1)) + 2) + ' ', source)
    with open(report, encoding='utf-8') as f:
        text = f.read()
    entries = list(re.finditer(r'(?m)^- Appendix [A-Z]: .*$', text))
    if not entries:
        print('appendix list not found')
        sys.exit(1)
    last = entries[-1]
    text = text[:last.end()] + f'\n- Appendix {letter}: {title} (`{rel}`)' + text[last.end():]
    block = (f'## Appendix {letter}. {title}\n\n**Source file:** `{rel}`, in full and word for word '
             f'(its own headings moved two levels down).\n**How far it was checked:** {status}\n\n'
             f'{lowered.strip()}\n')
    text = text.rstrip('\n') + '\n\n' + block
    with open(report, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(f'added Appendix {letter}; report now {os.path.getsize(report):,} bytes')


if __name__ == '__main__':
    main()

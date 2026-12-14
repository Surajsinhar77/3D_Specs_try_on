# Usage: C:\Python313\python.exe -I tables_to_blocks.py IN_FILE OUT_FILE
# Turns every Markdown table in the report into plain, easy-to-read blocks, without changing
# any word inside the cells:
#   - a numbered table row becomes a bold numbered line with the statement, then one bullet per
#     other column ("Evidence:", "Source:", "Checked:" ...);
#   - a two-column table (e.g. Label | Meaning) becomes a bullet list "**Label**: meaning";
#   - an "Address | Read | Rows" table becomes a bullet list "address (read ...; rows ...)".
# Lines are wrapped at 100 characters so the file is readable without a Markdown viewer.
# Prints how many rows were converted and any row it could not convert (left unchanged).
import re
import sys
import textwrap

WIDTH = 100
SHORT = {
    'Evidence (the quote or number itself)': 'Evidence',
    'Evidence (the number itself)': 'Evidence',
    'Evidence (names, and the quote where there is one)': 'Evidence',
    'Evidence (what the screenshots show)': 'Evidence (what the screenshots show)',
    'Source (URL; date read; local copy)': 'Source',
    'Why it failed (evidence)': 'Why it failed',
    "The owner's words (as typed, 2026-12-10)": "The owner's words (as typed, 2026-12-10)",
    'Our answer (JUDGEMENT)': 'Our answer (judgement)',
    'Target for our product (JUDGEMENT)': 'Target for our product (judgement)',
}
TITLE_PREFIX = {
    'Statement': '',
    'Goal': 'Goal: ',
    'Test': 'Test: ',
    'Retailer': 'Retailer: ',
    'Answer': '',
    'Reading': '',
    'Option': 'Option: ',
    'Learning': 'Learning: ',
    'Trap (JUDGEMENT)': 'Trap (judgement): ',
    'Not proven or not tested': 'Not proven or not tested: ',
}
ROW_ID = re.compile(r'^(?:\d+\.\d+[a-z]?|F\d+\.\d+[a-z]?|S\d+)$')
SEPARATOR = re.compile(r'^\|(\s*:?-+:?\s*\|)+\s*$')
RISKY_START = re.compile(r'^(?:[-+*] |#|\d+[.)] |>)')


def cells(line):
    parts = line.strip().split('|')
    if len(parts) < 3 or parts[0].strip() != '' or parts[-1].strip() != '':
        return None
    return [p.strip() for p in parts[1:-1]]


def wrap(text, first_prefix, next_prefix):
    lines = textwrap.wrap(text, width=WIDTH, initial_indent=first_prefix,
                          subsequent_indent=next_prefix, break_long_words=False,
                          break_on_hyphens=False)
    # A continuation line must not start like a list item or a heading: join it back.
    fixed = []
    for line in lines:
        if fixed and RISKY_START.match(line[len(next_prefix):]):
            fixed[-1] = fixed[-1] + ' ' + line[len(next_prefix):]
        else:
            fixed.append(line)
    return fixed


def convert_table(header, rows, problems):
    out = []
    names = [SHORT.get(h, h) for h in header]
    if header == ['Address', 'Read', 'Rows']:
        for r in rows:
            out += wrap(f'{r[0]} (read {r[1]}; rows {r[2]})', '- ', '  ')
        return out, len(rows)
    if len(header) == 2 and header[0] != '#':
        for r in rows:
            out += wrap(f'**{r[0]}**: {r[1]}', '- ', '  ')
        return out, len(rows)
    count = 0
    for r in rows:
        if header[0] == '#':
            # numbered table: "**<number>** <statement>", then one bullet per other column
            prefix = TITLE_PREFIX.get(header[1], header[1] + ': ')
            out += wrap(f'**{r[0]}** {prefix}{r[1]}', '', '')
            for name, value in zip(names[2:], r[2:]):
                out += wrap(f'**{name}:** {value}', '- ', '  ')
            out.append('')
            count += 1
        else:
            # any other table: "<first column's name>: <first cell>" is the title, the other
            # columns are bullets
            out += wrap(f'**{names[0]}: {r[0]}**', '', '')
            for name, value in zip(names[1:], r[1:]):
                out += wrap(f'**{name}:** {value}', '- ', '  ')
            out.append('')
            count += 1
    if out and out[-1] == '':
        out.pop()
    return out, count


def main():
    if len(sys.argv) != 3:
        print('usage: tables_to_blocks.py IN_FILE OUT_FILE')
        sys.exit(2)
    with open(sys.argv[1], encoding='utf-8') as f:
        lines = f.read().split('\n')
    out = []
    problems = []
    converted = 0
    i = 0
    while i < len(lines):
        line = lines[i]
        head = cells(line) if line.startswith('|') else None
        if head and i + 1 < len(lines) and SEPARATOR.match(lines[i + 1]):
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].startswith('|'):
                c = cells(lines[j])
                if c is None or len(c) != len(head):
                    problems.append(f'line {j + 1}: {len(c) if c else "?"} cells, header has {len(head)}; left as is')
                    rows.append(None)
                else:
                    rows.append(c)
                j += 1
            good = [r for r in rows if r is not None]
            if len(good) != len(rows):
                out.extend(lines[i:j])   # leave the whole table unchanged
            else:
                block, n = convert_table(head, good, problems)
                converted += n
                out.extend(block)
            i = j
            continue
        out.append(line)
        i += 1
    with open(sys.argv[2], 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    print(f'converted {converted} table rows into blocks')
    for p in problems:
        print('PROBLEM:', p)
    left = sum(1 for l in out if SEPARATOR.match(l))
    print(f'table separator lines left: {left}')


if __name__ == '__main__':
    main()

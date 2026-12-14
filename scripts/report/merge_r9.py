# Usage: C:\Python313\python.exe -I merge_r9.py R9_FILE REPORT_FILE [--dry-run]
# Puts the research file on frontier AI models (r9) into section 7 of the R&D report.
# - Takes r9's question sections ("## 1." to "## 8."), sorts them by number, and makes them
#   "### 7.N ..." sub-sections of the report.
# - Puts an "F" in front of every row number (1.1 -> F1.1) and adds a "Checked" column.
# - Puts r9's "Answer in short" table first and its "Not found / not checked" list last.
# - Replaces the placeholder line under "## 7." in the report; nothing else is changed.
import re
import sys
from pathlib import Path

PLACEHOLDER = 'Merged from docs/research/r9-frontier-models-vs-live-tryon.md (being researched in parallel)'
CHECKED = 'checker v3: see `docs/08-REPORT-CHECK.md`, r9 rows'


def split_sections(text):
    parts = re.split(r'(?m)^## ', text)
    sections = {}
    for part in parts[1:]:
        title, _, body = part.partition('\n')
        sections[title.strip()] = body
    return sections


def convert_table(body):
    out = []
    for line in body.splitlines():
        if line.startswith('| # |'):
            out.append(line + ' Checked |')
        elif re.match(r'^\|(-+\|)+\s*$', line):
            out.append(line + '---|')
        elif re.match(r'^\| \d+\.\d+[a-z]? \|', line):
            line = re.sub(r'^\| (\d+\.\d+[a-z]?) \|', r'| F\1 |', line)
            out.append(line + f' {CHECKED} |')
        elif re.match(r'^\| S\d \|', line):
            out.append(line + ' see the rows named |')
        else:
            out.append(line)
    return '\n'.join(out)


def main():
    if len(sys.argv) < 3:
        print('usage: merge_r9.py R9_FILE REPORT_FILE [--dry-run]')
        sys.exit(2)
    r9 = Path(sys.argv[1]).read_text(encoding='utf-8')
    report_path = Path(sys.argv[2])
    report = report_path.read_text(encoding='utf-8')
    if PLACEHOLDER not in report:
        print('placeholder not found in the report: nothing done')
        sys.exit(1)
    sections = split_sections(r9)
    numbered = []
    answer = None
    notfound = None
    for title, body in sections.items():
        m = re.match(r'(\d+)\. (.*)', title)
        if m:
            numbered.append((int(m.group(1)), m.group(2), body))
        elif title.startswith('Answer in short'):
            answer = body
        elif title.startswith('Not found'):
            notfound = body
    numbered.sort()
    lines = []
    lines.append('This section comes from a separate research file, `docs/research/r9-frontier-models-vs-live-tryon.md`')
    lines.append('(written 2026-12-11, 07:57 to 08:17), merged here whole so that the evidence is in this report.')
    lines.append('Its row numbers carry an F in front (F1.1 is that file\'s row 1.1); where a row\'s own text names')
    lines.append('other rows (for example "rows 1.1 to 1.11"), it means the F-rows of this section. Its labels are')
    lines.append('in the last-but-one column. Model names are those on the companies\' pages on 2026-12-11; they')
    lines.append('change often. OUR ARITHMETIC means arithmetic done here, shown in full, on numbers from other rows.')
    lines.append('')
    if answer:
        lines.append('### 7.0 The answer in short (JUDGEMENT, each row names the F-rows it rests on)')
        body = answer.strip('\n')
        # keep only from the table on (the intro paragraph repeats the owner's words)
        idx = body.find('| # |')
        intro = body[:idx].strip() if idx > 0 else ''
        table = body[idx:] if idx >= 0 else body
        if intro:
            lines.append('')
            lines.append(intro)
        lines.append('')
        lines.append(convert_table(table).rstrip())
        lines.append('')
    for num, title, body in numbered:
        lines.append(f'### 7.{num} {title}')
        lines.append(convert_table(body).rstrip())
        lines.append('')
    if notfound:
        body = notfound.split('FINISHED')[0].rstrip()
        lines.append('### 7.9 Not found, and not checked, on this question')
        lines.append(body)
        lines.append('')
    merged = '\n'.join(lines)
    new_report = report.replace(PLACEHOLDER, merged)
    if '--dry-run' in sys.argv:
        print(f'would insert {len(merged):,} characters, {merged.count(chr(10))} lines; sections: '
              + ', '.join(f'7.{n}' for n, _, _ in numbered))
        return
    report_path.write_text(new_report, encoding='utf-8')
    print(f'inserted {len(merged):,} characters into section 7')


if __name__ == '__main__':
    main()

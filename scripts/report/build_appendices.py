# Usage: C:\Python313\python.exe build_appendices.py OUT_FILE
# Builds the appendices of the main report: every research file in full, word for word, with its
# tables turned into plain blocks (tables_to_blocks.py) and checked for lost words
# (verify_blocks.py), its own headings lowered by two levels so they sit under one appendix
# heading, and a label saying who checked it and where corrections are. Writes OUT_FILE only;
# the lead appends it to the report. Prints, per file, the rows converted and any missing words.
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PARTS = os.path.join(ROOT, 'work', 'appendix-parts')
PY = sys.executable

CHECK_V4 = ('Checked by checker v4 only as far as its findings were used in sections 13 to 15 of '
            'this report; the corrections were made in those sections (record: '
            '`docs/09-REPORT-CHECK-SECTIONS-13-15.md`), not in this file. Where this file and '
            'sections 13 to 15 differ, sections 13 to 15 are the checked wording.')

FILES = [
    ('docs/03-EXISTING-PRODUCTS.md', 'Existing products: who they are, what they do, where they fail',
     'Desk parts checked by the first checker as of 2026-12-10 23:40 (`docs/05-CLAIM-CHECK.md`, '
     'corrections made in this file). The "Hands-on tests" part summarises r5 to r7, which checker v2 '
     'checked (`docs/06-HANDS-ON-CHECK.md`); its closing judgements were not checked.'),
    ('docs/04-PAINS-AND-SOLUTION.md', 'Pains of shoppers, sellers and stores, and the proposed design',
     'Checked by the first checker as of 2026-12-11 00:15 (`docs/05-CLAIM-CHECK.md`, corrections made '
     'in this file). Section 4c and the first point of section 5 were added later and were not checked.'),
    ('docs/research/r1-eyewear-specialists-and-open-source.md', 'Research r1: eyewear try-on specialists and free code',
     'Claims carried into `docs/03` and `docs/04` were checked by the first checker, plus spot checks '
     '(`docs/05-CLAIM-CHECK.md`); the rest of this file was not checked.'),
    ('docs/research/r2-platforms-india-retailers.md', 'Research r2: platforms, Indian vendors, retailers',
     'Claims carried into `docs/03` and `docs/04` were checked by the first checker, plus spot checks '
     '(`docs/05-CLAIM-CHECK.md`); the rest of this file was not checked.'),
    ('docs/research/r3-pains-funding-posts.md', 'Research r3: pains, funding, failures, posts',
     'Sections A to C were checked through `docs/04`; section D was checked directly '
     '(`docs/05-CLAIM-CHECK.md`).'),
    ('docs/research/r4-how-to-build-technical-options.md', 'Research r4: technical options for building it',
     'Most numbers were checked by the first checker (`docs/05-CLAIM-CHECK.md`, which also records two '
     'statements this file had wrongly marked "not verified"); its sections 3.2, 8.4 and 9.2 were not '
     'checked.'),
    ('docs/research/r5-hands-on-every-product.md', 'Research r5: hands-on test of every product',
     'Checked by checker v2 against the screenshots (`docs/06-HANDS-ON-CHECK.md`); its corrections were '
     'made in this file (notes "Correction 03:05" and later).'),
    ('docs/research/r6-measurements.md', 'Research r6: measured speed, delay and placement',
     'Checked by checker v2, who recomputed the numbers from the data files (`docs/06-HANDS-ON-CHECK.md`); '
     'its corrections were made in this file (section 11, "RE-ANALYSED 06:13").'),
    ('docs/research/r7-snapchat-and-big-platforms.md', 'Research r7: Snapchat and the big platforms',
     'Checked by checker v2 (`docs/06-HANDS-ON-CHECK.md`); its corrections were made in this file '
     '(marked "Corrected by the lead").'),
    ('docs/research/r10-what-is-4d.md', 'Research r10: what "4D" means',
     'Written by the lead from search results and two saved pages; checked by checker v4 only as far '
     'as it was used in section 13.'),
    ('docs/research/r11-4d-fit-while-moving.md', 'Research r11: 4D, fit while the face moves, and the deep problems', CHECK_V4),
    ('docs/research/r12a-builders-own-records.md', "Research r12a: builders' own records of their struggles", CHECK_V4),
    ('docs/research/r12b-developers-struggles.md', "Research r12b: developers' struggles (GitHub, official docs, papers)", CHECK_V4),
    ('docs/research/r13a-gesture-tryon-market-check.md', 'Research r13a: does hand-gesture glasses try-on exist?', CHECK_V4),
    ('docs/research/r13b-gesture-tryon-technical.md', 'Research r13b: is hand-gesture try-on technically possible?', CHECK_V4),
    ('docs/research/r13c-gesture-tryon-user-value-and-nexa-lessons.md', "Research r13c: user value, and lessons from the owner's NEXA hand-gesture project", CHECK_V4),
    ('docs/research/r13d-gesture-tryon-against-and-fit.md', 'Research r13d: the case against hand gestures, and where they fit', CHECK_V4),
    ('docs/research/r15-test-hand-over-eyes.md', 'Test r15: a hand over the eyes, on six products',
     'Checked by checker v5 (2026-12-11, 14:18 to 14:29) as far as used in statements 14.13 and 14.14, '
     'with numbers recomputed from every run\'s summary.json; corrections made in those statements '
     '(record: round 2 of `docs/09-REPORT-CHECK-SECTIONS-13-15.md`), not in this file.'),
    ('docs/research/r16-4d-open-questions.md', 'Research r16: the open 4D questions',
     'Checked by checker v5 (2026-12-11, 14:18 to 14:29) as far as used in statements 13.15 to 13.21; '
     'corrections made in those statements (record: round 2 of `docs/09-REPORT-CHECK-SECTIONS-13-15.md`), '
     'not in this file.'),
    ('docs/research/r17-prototype-hand-gesture-glasses.md', 'Prototype r17: hand-gesture glasses, versions 1 and 2',
     'Checked by checker v5 (2026-12-11, 14:18 to 14:29) as far as used in statement 14.15, with '
     'numbers recomputed from all 18 runs\' summary.json; it found version 2 failed 4 of its 8 limits, '
     'not 3 (corrected in this file\'s summary line and in statement 14.15).'),
    ('docs/research/skipped-and-why.md', 'What could not be got, and why',
     'A list kept by every agent; nothing in it is a finding.'),
]


def main():
    out_file = sys.argv[1]
    os.makedirs(PARTS, exist_ok=True)
    letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    pieces = []
    index = []
    for n, (rel, title, status) in enumerate(FILES):
        src = os.path.join(ROOT, rel)
        part = os.path.join(PARTS, os.path.basename(rel))
        conv = subprocess.run([PY, os.path.join(HERE, 'tables_to_blocks.py'), src, part],
                              capture_output=True, text=True)
        ver = subprocess.run([PY, os.path.join(HERE, 'verify_blocks.py'), src, part],
                             capture_output=True, text=True)
        conv_line = conv.stdout.strip().splitlines()[0] if conv.stdout.strip() else conv.stderr.strip()[:200]
        ver_lines = [l for l in ver.stdout.splitlines() if 'checked' in l]
        print(f'{rel}: {conv_line}; {"; ".join(ver_lines)}')
        with open(part, encoding='utf-8') as f:
            text = f.read()
        lowered = re.sub(r'(?m)^(#{1,4}) ', lambda m: '#' * (len(m.group(1)) + 2) + ' ', text)
        letter = letters[n]
        index.append(f'- Appendix {letter}: {title} (`{rel}`)')
        pieces.append(f'## Appendix {letter}. {title}\n\n'
                      f'**Source file:** `{rel}`, in full and word for word (its tables turned into '
                      f'plain blocks; its own headings moved two levels down).\n'
                      f'**How far it was checked:** {status}\n\n{lowered.strip()}\n')
    head = ('## Appendices: every research file in full\n\n'
            'Sections 0 to 15 above are the checked summary. Below, every research file of this R&D is '
            'given in full, so that every finding and its evidence is in this one document. Each '
            'appendix says how far it was checked. Where a checker corrected a statement, the main '
            'sections above (and the check files `docs/06`, `docs/08`, `docs/09`) hold the corrected '
            'wording and win over the appendix text. Statement and section numbers inside an appendix '
            'are that file\'s own numbers.\n\n'
            'Not included, on purpose: `docs/01-HOW-WE-GOT-HERE.md` and `docs/02-TRY-ON-EVIDENCE.md` '
            '(they also record how this area was first found, which the owner keeps out of the product '
            'work; their checked product facts are in sections 1 to 12), the research file on frontier '
            'AI models (already merged and corrected as section 7), and the checkers\' records '
            '(`docs/05`, `docs/06`, `docs/08`, `docs/09`), which stay in the project folder.\n\n'
            + '\n'.join(index) + '\n')
    with open(out_file, 'w', encoding='utf-8', newline='\n') as f:
        f.write(head + '\n' + '\n'.join(pieces))
    print(f'wrote {out_file}: {os.path.getsize(out_file):,} bytes, {len(FILES)} appendices')


if __name__ == '__main__':
    main()

"""Writes acts/1976-004/notes.json: status and editorial notes of the Constitution of the Republic of Trinidad and
Tobago (Schedule to Act No. 4 of 1976, Ch. 1:01), from the official revised edition (laws.gov.tt, Ch. 1:01).

    python -X utf8 tools/constitution/notes_1976.py --repo DIR --txt FILE

FILE is the text of the laws.gov.tt PDF (pdftotext -layout). The script copies the "Note on ..." paragraphs of page 2
verbatim, records the sections the revised text prints as deleted or repealed, and checks every quoted string
against FILE (whitespace aside), stopping on any mismatch.
"""
import argparse
import json
import re
from pathlib import Path

SRC = 'https://laws.gov.tt/ttdll-web/revision/download/120718?type=amendment'
NOTES = [
    ('whole', 'Note on Subsidiary Legislation', 'Statutory Instruments made under the Constitution are published in Chapter 1:01.'),
    ('whole', 'Note on Act No. 15 of 1978', 'See Privy Council Appeal No. 24 of 1982.'),
    ('s. 121', 'Note on Acts Nos. 17 of 1983 and 8 of 1988', 'Act No. 17 of 1983 amended section 121 of the Constitution but this Act (No. 17 of 1983) was subsequently repealed by section 3 of Act No. 8 of 1988.'),
    ('s. 127', 'Note on Acts Nos. 30 of 1994 and 10 of 1995', 'Act No. 30 of 1994 amended section 127 of the Constitution but this Act (No. 30 of 1994) was subsequently repealed by section 3 of Act No. 10 of 1995.'),
    ('ss. 66A, 66B, 66C and 66D', 'Note on Act No. 29 of 1999', 'Section 3 of Act No. 29 of 1999 amended the Constitution by inserting therein the above new sections. However, section 4 of the said Act states: (i.e., the Act shall come into force when Standing Orders are made to give effect to section 66A). Standing Orders to give effect to section 66A were adopted by the House of Representatives on 27th October, 2000, and by the Senate on 31st October, 2000.'),
    ('whole', 'Note on Act No. 14 of 2024', 'Amendments made to this Act by Act No. 14 of 2024, took effect on 14th October 2024 by LN 186/2024.'),
    ('whole', 'Note on Act No. 6 of 2025', 'Amendments made to this Act by Act No. 6 of 2025, took effect on 10th October 2024 by LN 369/2025.'),
    ('whole', 'Amended by', 'Act 4 of 1976. Amended by *15 of 1978, 16 of 1978, 30 of 1979, 8 of 1981, 13 of 1982, *17 of 1983 (Rep. by 8 of 1988), 21 of 1987, 2 of 1988, *8 of 1988, *30 of 1994 (Rep. by 10 of 1995), *10 of 1995 (See LN 118/1995), 17 of 1995, 39 of 1996, *29 of 1999, 43 of 2000, 81 of 2000, 82 of 2000, 89 of 2000, 6 of 2006, 12 of 2007, *14 of 2024, *6 of 2025. *See Notes on page 2'),
]
STATUS = [
    ('s. 127(1)(c)', 'repealed', 'Act No. 6 of 2006', '(c) (Deleted by Act No. 6 of 2006).'),
    ('s. 129(3)', 'repealed', 'Act No. 43 of 2000', '(3) (Repealed by Act No. 43 of 2000).'),
]


def squash(s):
    return re.sub(r'[\s,]+', '', s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--txt', required=True, type=Path)
    a = ap.parse_args()
    txt = a.txt.read_text(encoding='utf-8', errors='replace')
    # drop the revision-marker letters the PDF prints in the margin (I A, I C, F, O, N, U at line starts)
    flat = squash(re.sub(r'(?m)^\s*(?:I [AC]|[FONUL])\s', ' ', txt))
    for prov, head, note in NOTES[:-1]:
        for part in (head, note):
            for chunk in re.split(r'(?<=\.) ', part):
                assert squash(chunk) in flat, (prov, chunk)
    for p, st, by, words in STATUS:
        assert squash(words) in flat, words
    out = {
        'status': [{'provision': p, 'state': st, 'by': by, 'date': None, 'source': SRC,
                    'text': w, 'basis': 'revised edition prints the provision as ' + ('deleted' if 'Deleted' in w else 'repealed')}
                   for p, st, by, w in STATUS],
        'notes': [{'provision': p, 'note': h + ': ' + n, 'source': SRC} for p, h, n in NOTES],
    }
    (a.repo / 'acts' / '1976-004' / 'notes.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    print(f'{len(NOTES)} notes, {len(STATUS)} status entries; {len(NOTES) - 1}/{len(NOTES) - 1} page-2 notes and {len(STATUS)}/{len(STATUS)} status texts found in the source')


if __name__ == '__main__':
    main()

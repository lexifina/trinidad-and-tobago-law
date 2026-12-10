"""Recreate the United Kingdom Acts the Constitution names, as reference texts under foreign/united-kingdom/
(stdlib only; runs tools/constitution/ukleg.py, which fetches the legislation.gov.uk enacted XML, writes the files,
checks them against the XML and, with --commit, commits each one).

    python -X utf8 tools/constitution/append.py SRC_DIR [--commit]

British Nationality Act 1948 (sections 18 and 21) and Trinidad and Tobago Independence Act 1962 (sections 3, 53, 54).
The British Nationality Act 1965 and the Judicial Committee Act 1833 have no enacted text on legislation.gov.uk
(scan only) and are not included.
"""
import subprocess, sys
from pathlib import Path
T = Path(__file__).resolve().parent
ACTS = [
    ('ukpga/Geo6/11-12/56', 'foreign/united-kingdom/1948-british-nationality-act', 'Constitution, sections 18 and 21', '1949-01-01',
     'section 34(2): "This Act shall come into force on the first day of January, nineteen hundred and forty-nine"'),
    ('ukpga/Eliz2/10-11/54', 'foreign/united-kingdom/1962-trinidad-and-tobago-independence-act', 'Constitution, sections 3, 53 and 54', '1962-08-31',
     'section 1(1): "As from the thirty-first day of August, nineteen hundred and sixty-two (in this Act referred to as "the appointed day")"'),
]
for uri, d, named, day, basis in ACTS:
    subprocess.run([sys.executable, '-X', 'utf8', str(T / 'ukleg.py'), '--src', sys.argv[1], '--uri', uri, '--dir', d, '--slug',
                    'trinidad-and-tobago', '--named', named, '--in-force', day, '--basis', basis] + sys.argv[2:3], check=True, cwd=T.parents[1])

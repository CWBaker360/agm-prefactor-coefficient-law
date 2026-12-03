"""Check all 25 printed v1.3 table cells against high-precision AGM values."""
from pathlib import Path
from decimal import Decimal
import re
import mpmath as mp
from verify_agm_v1_3 import run

root = Path(__file__).resolve().parents[1]
tex = (root / 'paper/agm_prefactor_v1_3.tex').read_text(encoding='utf-8')
rows = run(2000)
with mp.workdps(100):
    count = 0
    for j, block in enumerate(re.findall(r'\\begin\{tabular\}.*?\\end\{tabular\}', tex, re.S)):
        for line in block.splitlines():
            m = re.match(r'^(\d+)\s*&\s*(.*)', line)
            if not m:
                continue
            n = int(m[1]); cells = re.findall(r'\$([^$]+)\$', m[2])
            if j == 0:
                values = [mp.mpf(rows[n][2])]
            elif j == 1:
                values = [mp.mpf(rows[n][3]), mp.mpf(rows[n+1][1])/mp.mpf(rows[n][1])*mp.exp(2**(n+1)*mp.pi)]
            elif j == 2:
                values = [mp.mpf(rows[n][6]), mp.mpf(rows[n][9])]
            else:
                raise AssertionError('Unexpected table')
            assert len(cells) == len(values)
            for cell, value in zip(cells, values):
                d = Decimal(re.sub(r'\\times10\^\{(-?\d+)\}', r'E\1', cell))
                half = mp.mpf('0.5') * mp.power(10, d.as_tuple().exponent)
                assert abs(value-mp.mpf(str(d))) < half, (j+1,n,cell)
                count += 1
    assert count == 25, count
    print('PASS: 25/25 manuscript cells satisfy half-last-unit rounding')

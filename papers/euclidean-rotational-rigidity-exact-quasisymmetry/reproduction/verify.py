#!/usr/bin/env python3
"""Run selected exact certificates against this package in a fresh directory."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile


PROOFS = Path(__file__).resolve().parent / 'proofs'
CHECKS = {
    'quartic': 'spatial_curve_bounded_stationary_fourth.py',
    'arclength': 'independent_arclength/curve_stationary_time_variation.py',
    'closure': 'spatial_curve_regular_trace/short_cold.py',
    'full-trace': 'spatial_curve_regular_trace/cold.py',
    'relative-pivots': 'independent_arclength/curve_relative_pivot_audit.py',
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checks', nargs='*', metavar='CHECK',
                        help='default: quartic arclength closure; available: ' + ', '.join(CHECKS))
    selected = parser.parse_args().checks or ['quartic', 'arclength', 'closure']
    for name in selected:
        if name not in CHECKS:
            parser.error(f'unknown check {name!r}')
    if sys.flags.optimize:
        parser.error('the exact checks require Python assertions; run without -O or -OO')
    # Restrict first-party imports to the packaged sources. The active interpreter
    # supplies installed third-party libraries and can live anywhere.
    env = dict(os.environ, PYTHONPATH=str(PROOFS), PYTHONDONTWRITEBYTECODE='1')
    env.pop('PYTHONOPTIMIZE', None)
    for name in selected:
        with tempfile.TemporaryDirectory(prefix='stellarator-certificate-') as work:
            print(f'[{name}]', flush=True)
            subprocess.run([sys.executable, '-B', '-u', str(PROOFS / CHECKS[name])],
                           check=True, cwd=work, env=env)
            print(f'PASS {name}', flush=True)


if __name__ == '__main__':
    main()

"""Rerun the retained appendix solver without replacing historical results."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'code/endpoint_verify.py'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mu', type=float, nargs='+', default=[1e-6])
    parser.add_argument('--ell', type=float, nargs='+', default=[0.0])
    parser.add_argument('--output', type=Path,
                        default=ROOT / 'results/retained_incompressible_rerun.json')
    args = parser.parse_args()
    if not all(0 < mu < 1 for mu in args.mu):
        parser.error('Every mu must lie in (0,1).')
    spec = importlib.util.spec_from_file_location('retained_dust_endpoint', SOURCE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rows = [module.solve(mu, ell) for ell in args.ell for mu in args.mu]
    payload = {
        'kind': 'rerun_of_retained_author_solver',
        'source': '../code/endpoint_verify.py',
        'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'historical_output_untouched': True,
        'independent_implementation': False,
        'interval_certificate': False,
        'samples': rows,
    }
    # A separate continuation output is intentional: the source program's main
    # block writes to the archived case and is not invoked here.
    historical = ROOT.parent / 'results/endpoint_log_coordinate_results.json'
    if args.output.resolve() == historical.resolve():
        parser.error('Use a continuation output path; the archived result is retained.')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'samples': len(rows),
                      'max_normalized_residual': max(r['normalized_residual'] for r in rows)}, indent=2))


if __name__ == '__main__':
    main()

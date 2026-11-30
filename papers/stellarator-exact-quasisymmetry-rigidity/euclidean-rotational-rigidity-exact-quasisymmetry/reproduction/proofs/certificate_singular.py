"""Run installed Singular for exact certificate calculations."""
import os
import shutil
import subprocess


def run_singular(source, *, binary=None, options=('-q',), timeout=None):
    requested = binary or os.environ.get('SINGULAR') or 'Singular'
    executable = shutil.which(requested)
    if executable is None:
        raise FileNotFoundError(f'Singular executable {requested!r} was not found. Set SINGULAR or put Singular on PATH.')
    result = subprocess.run([executable, *options], input=source, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            check=True, timeout=timeout)
    if any(line.lstrip().startswith('?') for line in result.stdout.splitlines()):
        raise RuntimeError(result.stdout)
    return result.stdout

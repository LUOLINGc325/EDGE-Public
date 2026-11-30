"""Exact characteristic-zero ideal checks using installed Singular."""
from certificate_singular import run_singular


def sg(source):
    return run_singular(source)

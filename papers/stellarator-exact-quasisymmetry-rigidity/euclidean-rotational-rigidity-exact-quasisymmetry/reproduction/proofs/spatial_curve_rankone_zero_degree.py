"""Rebuild the rank-one and slow-shear degree bounds from the equilibrium equations."""
from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    directory = Path(__file__).resolve().parent
    for source in (
        "spatial_curve_zero_slow_bounded_degree.py",
        "spatial_curve_zero_slow_unbounded_degree.py",
        "spatial_curve_zero_slow_critical_bounded_ratio.py",
        "spatial_curve_zero_slow_critical_coupled.py",
        "spatial_curve_rankone_zero_finite_parameter.py",
        "spatial_curve_rankone_zero_contact.py",
        "spatial_curve_rankone_zero_slow.py",
        "spatial_curve_rankone_zero_centers.py",
    ):
        subprocess.run([sys.executable, str(directory / source)], check=True)

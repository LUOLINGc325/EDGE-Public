"""Reconstruct the zero-fiber degree bound from the equilibrium equations."""
from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    for name in (
        "spatial_curve_strong_zero_center_values",
        "spatial_curve_strong_zero_finiteness",
        "spatial_curve_strong_zero_real_exception",
        "spatial_curve_finite0_indices",
        "spatial_curve_finite0_strongM_indices",
        "spatial_curve_finite0_strongM_primary",
        "spatial_curve_finite0_zero_h03",
    ):
        subprocess.run([sys.executable, str(here / (name + ".py"))], check=True)

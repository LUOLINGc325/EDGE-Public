"""Run the joint fixed-point and double-zero constraints from their physical sources."""
from pathlib import Path
import sys
import spatial_curve_stationary_polar_fourth as fourth
from first_order import check_first
from third_series import check_higher


def compare(row_file):
    check_higher(check_first(row_file))


if __name__ == '__main__':
    if len(sys.argv) == 1:
        fourth.rebuild(compare)
    else:
        row_file = Path(sys.argv[1]).resolve()
        fourth.classify(row_file)
        compare(row_file)

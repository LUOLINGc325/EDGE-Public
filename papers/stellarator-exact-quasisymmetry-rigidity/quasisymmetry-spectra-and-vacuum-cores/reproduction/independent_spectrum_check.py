"""Check the elliptic RMS with interval quadrature and the spectra with SciPy."""

import argparse
from collections import defaultdict
from io import BytesIO
import json
from math import fsum, gcd, isclose, isqrt, sqrt
import re

from spectrum_benchmarks import HERE, load_inputs


SCALE = 10**75


def fraction(numerator, denominator=1):
    scaled = numerator * SCALE
    return scaled // denominator, -(-scaled // denominator)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def subtract(a, b):
    return a[0] - b[1], a[1] - b[0]


def multiply(a, b):
    corners = [x * y for x in a for y in b]
    return min(corners) // SCALE, -(-max(corners) // SCALE)


def divide(a, b):
    if b[0] <= 0:
        raise ValueError("Division requires a positive denominator interval")
    return multiply(a, (SCALE**2 // b[1], -(-SCALE**2 // b[0])))


def sqrt_interval(a):
    return isqrt(a[0] * SCALE), isqrt(a[1] * SCALE) + 1


def axis_enclosure():
    one, zero = fraction(1), fraction(0)
    two = fraction(2)
    step_cosine, step_sine = zero, one
    # Five half angles from pi/2 give the sampling step 2*pi/128.
    for _ in range(5):
        step_cosine, step_sine = (sqrt_interval(divide(add(one, step_cosine), two)),
                                  sqrt_interval(divide(subtract(one, step_cosine), two)))
    kappa, gamma = fraction(9, 41), fraction(9, 32)
    cosine, sine = one, zero
    moments = [zero, zero, zero]
    for _ in range(128):
        argument = multiply(gamma, sine)
        square = multiply(argument, argument)
        term = hyperbolic = one
        for k in range(1, 26):
            term = divide(multiply(term, square), fraction((2 * k - 1) * (2 * k)))
            hyperbolic = add(hyperbolic, term)
        # Since |argument| < 0.3, the cosh tail is below 2*0.3**52/52! < 2e-75.
        hyperbolic = hyperbolic[0] - 2, hyperbolic[1] + 2
        factor = divide(hyperbolic, sqrt_interval(add(one, multiply(kappa, cosine))))
        integrand = hyperbolic
        for k in range(3):
            moments[k] = add(moments[k], integrand)
            integrand = multiply(integrand, factor)
        cosine, sine = (subtract(multiply(cosine, step_cosine), multiply(sine, step_sine)),
                        add(multiply(cosine, step_sine), multiply(sine, step_cosine)))
    # The complex strip bound gives 16/(exp(128)-1) < 1e-53 for each mean.
    moments = [divide(moment, fraction(128)) for moment in moments]
    moments = [(lo - 10**22, hi + 10**22) for lo, hi in moments]
    mean = divide(moments[1], moments[0])
    variance = multiply(fraction(8, 41),
                        subtract(divide(moments[2], moments[0]), multiply(mean, mean)))
    lower, upper = sqrt_interval(variance)
    if not (3540798097054290 * 10**58 < lower <= upper < 3540798097054331 * 10**58):
        raise ValueError("Published elliptic-axis RMS interval failed")
    return f"0.{lower:075d}", f"0.{upper:075d}"


def netcdf_surfaces(data):
    from scipy.io import netcdf_file

    with netcdf_file(BytesIO(data), mode="r", mmap=False) as nc:
        var = nc.variables
        m, n = var["ixm_b"].data, var["ixn_b"].data
        cosine = var["bmnc_b"].data
        sine = var["bmns_b"].data if "bmns_b" in var else None
        flux = var["phi_b"].data
        for i, j in enumerate(var["jlist"].data):
            s = (flux[j - 2] + flux[j - 1] - 2 * flux[0]) / (2 * (flux[-1] - flux[0]))
            sin_row = sine[i] if sine is not None else [0.0] * len(m)
            yield float(s), [(int(a), int(b), float(c), float(d))
                             for a, b, c, d in zip(m, n, cosine[i], sin_row)]


def ascii_surfaces(data):
    lines = data.decode("ascii").splitlines()
    periods = int(lines[5].split()[3])
    s, modes = None, []
    mode_pattern = re.compile(r"^[-+]?\d+\s+[-+]?\d+\s")
    for i, raw in enumerate(lines):
        line = raw.strip()
        if line.startswith("s ") and "iota" in line:
            if s is not None:
                yield s, modes
            s = float(lines[i + 2].split()[0])
            modes = []
        elif s is not None and mode_pattern.match(line):
            parts = line.split()
            if len(parts) == 6:
                modes.append((int(parts[0]), periods * int(parts[1]), float(parts[5]), 0.0))
    if s is not None:
        yield s, modes


def surface(s, modes):
    by_line = defaultdict(float)
    power = []
    mean = None
    for m, n, cosine, sine in modes:
        if (m, n) == (0, 0):
            mean = cosine
            continue
        contribution = (cosine**2 + sine**2) / 2
        power.append(contribution)
        if m:
            divisor = gcd(m, n)
            sign = 1 if m > 0 else -1
            by_line[sign * m // divisor, sign * n // divisor] += contribution
    if mean is None:
        raise ValueError("Missing mean field")
    return s, mean, fsum(power), by_line, len(modes)


def compare(value, expected):
    if not isclose(value, expected, rel_tol=1e-10, abs_tol=1e-16):
        raise ValueError(f"Expected {expected}, found {value}")


def compare_spectra(source, data, expected):
    parse = netcdf_surfaces if source["format"] == "netcdf_classic" else ascii_surfaces
    rows = [surface(s, modes) for s, modes in parse(data)]
    if source["id"] != expected["id"]:
        raise ValueError("Reference order changed")
    if len(rows) != len(expected["rows"]):
        raise ValueError("Unexpected surface count")
    integrated = defaultdict(float)
    power, mean_squared = [], []
    for i, (row, target) in enumerate(zip(rows, expected["rows"])):
        s, mean, energy, by_line, mode_count = row
        best = max(by_line, key=by_line.get)
        if list(best) != target["primitive_m_n"] or mode_count != target["mode_count"]:
            raise ValueError(f"Unexpected harmonic packing at s={s}")
        compare(s, target["s"])
        compare(mean, target["B00_T"])
        compare(energy, target["total_nonconstant_power_T2"])
        compare(by_line[best], target["best_line_power_T2"])
        left = rows[i - 1][0] if i else s
        right = rows[i + 1][0] if i + 1 < len(rows) else s
        weight = (right - left) / 2
        power.append(weight * energy)
        mean_squared.append(weight * mean**2)
        for line, value in by_line.items():
            integrated[line] += weight * value
    energy = fsum(power)
    best = max(integrated, key=integrated.get)
    retained = integrated[best]
    defect = energy - retained
    quartic = energy**2 - fsum(value**2 for value in integrated.values())
    values = {"E_T2": energy, "W_T2": retained, "D_T2": defect, "P_T4": quartic,
              "captured_fraction": retained / energy, "integral_B00_squared_T2": fsum(mean_squared),
              "rms_relative": sqrt(defect / fsum(mean_squared))}
    result = expected["radial"]
    if list(best) != result["common_primitive_m_n"]:
        raise ValueError("The best common line changed")
    for name, value in values.items():
        compare(value, result[name])
    return {"id": source["id"], "surface_count": len(rows), "common_primitive_m_n": best, **values}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--axis-only", action="store_true",
                        help="Run interval quadrature without SciPy or data downloads")
    parser.add_argument("paths", metavar="INPUT", nargs="*",
                        help="Three local files in manifest order. Omit to download.")
    args = parser.parse_args()
    result = {"axis_rms_interval": axis_enclosure()}
    if not args.axis_only:
        reference = json.loads((HERE / "spectrum-results.json").read_text(encoding="utf-8"))
        result["cases"] = [compare_spectra(source, data, expected)
                           for (source, data), expected in zip(load_inputs(args.paths), reference["cases"])]
        if len(result["cases"]) != 3:
            raise ValueError("Expected all three benchmark cases")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

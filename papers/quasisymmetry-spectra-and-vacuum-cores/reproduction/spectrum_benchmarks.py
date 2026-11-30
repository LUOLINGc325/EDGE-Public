"""Reproduce the three integrated Boozer-spectrum benchmarks with Python 3."""

import argparse
from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path
import struct
from urllib.request import urlopen


HERE = Path(__file__).resolve().parent
TYPE_FORMATS = {1: "b", 2: "B", 3: "h", 4: "i", 5: "f", 6: "d"}
FORBIDDEN = (0, 1)


class ClassicNetCDF:
    """Read fixed-size numeric variables from CDF-1 and CDF-2 files."""

    def __init__(self, data):
        if data[:4] not in (b"CDF\x01", b"CDF\x02"):
            raise ValueError("Expected CDF-1 or CDF-2")
        self.data = data
        self.offset = 4
        if self.word() != 0:
            raise ValueError("Expected fixed-size variables")
        self.dimensions = self.items(10, self.dimension)
        self.items(12, self.skip_attribute)
        self.variables = dict(self.items(11, self.variable))

    def word(self, fmt="I"):
        value, = struct.unpack_from(">" + fmt, self.data, self.offset)
        self.offset += struct.calcsize(">" + fmt)
        return value

    def padded_bytes(self, count):
        start = self.offset
        self.offset += (count + 3) // 4 * 4
        return self.data[start:start + count]

    def name(self):
        return self.padded_bytes(self.word()).decode("ascii")

    def items(self, tag, read):
        actual, count = self.word(), self.word()
        if actual != tag and (actual, count) != (0, 0):
            raise ValueError(f"Invalid NetCDF list tag {actual}")
        return [read() for _ in range(count)]

    def dimension(self):
        return self.name(), self.word()

    def skip_attribute(self):
        self.name()
        fmt = TYPE_FORMATS[self.word()]
        self.padded_bytes(struct.calcsize(">" + fmt) * self.word())

    def variable(self):
        name = self.name()
        shape = tuple(self.dimensions[self.word()][1] for _ in range(self.word()))
        self.items(12, self.skip_attribute)
        fmt = TYPE_FORMATS[self.word()]
        self.word()  # Padded variable size.
        offset = self.word("Q" if self.data[3] == 2 else "I")
        return name, (shape, fmt, offset)

    def read(self, name):
        shape, fmt, offset = self.variables[name]
        return struct.unpack_from(f">{math.prod(shape)}{fmt}", self.data, offset)


def read_boozmn(data):
    nc = ClassicNetCDF(data)
    periods, = nc.read("nfp_b")
    aspect, = nc.read("aspect_b")
    m, n = nc.read("ixm_b"), nc.read("ixn_b")
    flux, jlist = nc.read("phi_b"), nc.read("jlist")
    cosine = nc.read("bmnc_b")
    has_sine = "bmns_b" in nc.variables
    sine = nc.read("bmns_b") if has_sine else [0.0] * len(cosine)
    if (nc.variables["bmnc_b"][0] != (len(jlist), len(m)) or len(n) != len(m)
            or len(sine) != len(cosine) or flux[0] != 0 or flux[-1] == 0
            or any(j < 2 or j > len(flux) for j in jlist)):
        raise ValueError("Invalid Boozmn coefficient dimensions or flux grid")
    surfaces = []
    for i, j in enumerate(jlist):
        start, end = i * len(m), (i + 1) * len(m)
        s = (flux[j - 2] + flux[j - 1]) / (2 * flux[-1])
        surfaces.append((s, j, list(zip(m, n, cosine[start:end], sine[start:end]))))
    return periods, aspect, has_sine, surfaces


def read_geiger(data):
    lines = data.decode("ascii").splitlines()
    index = next(i for i, line in enumerate(lines) if line.strip().startswith("m0b"))
    fields = lines[index + 1].split()
    expected, periods = int(fields[2]), int(fields[3])
    aspect = float(fields[6]) / float(fields[5])
    surfaces = []
    index += 2
    while index < len(lines):
        line = lines[index].strip()
        if line.startswith("s ") and "iota" in line:
            s = float(lines[index + 2].split()[0])
            surfaces.append((s, None, []))
            index += 4
            continue
        if line:
            fields = line.split()
            if len(fields) != 6 or not surfaces:
                raise ValueError(f"Invalid Geiger record on line {index + 1}")
            values = [float(value.lower().replace("d", "e")) for value in fields]
            if not all(math.isfinite(value) for value in values):
                raise ValueError(f"Non-finite Geiger record on line {index + 1}")
            m, n = int(fields[0]), int(fields[1]) * periods
            surfaces[-1][2].append((m, n, values[5], 0.0))
        index += 1
    if len(surfaces) != expected:
        raise ValueError("Incorrect Geiger surface count")
    return periods, aspect, False, surfaces


def rank_lines(powers):
    return sorted(((key, value) for key, value in powers.items() if key != FORBIDDEN),
                  key=lambda item: (-item[1], item[0]))


def surface_record(s, j, modes, periods):
    seen = set()
    powers = defaultdict(float)
    grouped_modes = []
    mean = None
    for m, n, cosine, sine in modes:
        if (m, n) in seen or n % periods or m < 0 or (m == 0 and n < 0):
            raise ValueError("Unexpected harmonic packing")
        if not (math.isfinite(cosine) and math.isfinite(sine)):
            raise ValueError("Non-finite coefficient")
        seen.add((m, n))
        if (m, n) == (0, 0):
            mean = cosine
            continue
        divisor = math.gcd(m, n)
        line = (m // divisor, n // divisor)
        weight = (cosine * cosine + sine * sine) / 2
        powers[line] += weight
        grouped_modes.append((line, m, n, cosine, sine, weight))
    if not mean or not math.isfinite(s):
        raise ValueError("Invalid mean or surface coordinate")
    ranked = rank_lines(powers)
    best, best_power = ranked[0]
    outside = [mode for mode in grouped_modes if mode[0] != best]
    total = math.fsum(mode[5] for mode in grouped_modes)
    defect = math.fsum(mode[5] for mode in outside)
    if not math.isclose(total, best_power + defect, rel_tol=1e-12):
        raise ValueError("Surface power identity failed")
    peak = max(outside, key=lambda mode: mode[5], default=None)
    row = {
        "s": s, "B00_T": mean, "primitive_m_n": best, "mode_count": len(modes),
        "m_max": max(m for m, _, _, _ in modes),
        "abs_n_max": max(abs(n) for _, n, _, _ in modes),
        "total_nonconstant_power_T2": total, "best_line_power_T2": best_power,
        "second_line_power_T2": ranked[1][1] if len(ranked) > 1 else 0.0,
        "excluded_m0_power_T2": powers[FORBIDDEN], "defect_power_T2": defect,
        "rms_T": math.sqrt(defect), "rms_relative": math.sqrt(defect) / abs(mean),
        "max_breaking_mode_m_n": peak[1:3] if peak else None,
        "max_breaking_mode_amplitude_T": math.hypot(*peak[3:5]) if peak else 0.0,
    }
    if j is not None:
        row["jlist"] = j
    return row, powers


def radial_summary(surfaces, periods):
    rows, spectra = zip(*(surface_record(*surface, periods) for surface in surfaces))
    grid = [row["s"] for row in rows]
    if len(grid) < 2 or any(b <= a for a, b in zip(grid, grid[1:])):
        raise ValueError("An increasing radial grid with at least two surfaces is required")
    weights = [(grid[min(i + 1, len(grid) - 1)] - grid[max(i - 1, 0)]) / 2
               for i in range(len(grid))]
    energy = math.fsum(w * row["total_nonconstant_power_T2"] for w, row in zip(weights, rows))
    mean_power = math.fsum(w * row["B00_T"]**2 for w, row in zip(weights, rows))
    integrated = defaultdict(float)
    for w, powers in zip(weights, spectra):
        for key, power in powers.items():
            integrated[key] += w * power
    ranked = rank_lines(integrated)
    best, retained = ranked[0]
    forbidden = integrated[FORBIDDEN]
    defect = forbidden + math.fsum(power for _, power in ranked[1:])
    allowed_squared = math.fsum(power**2 for _, power in ranked)
    quartic = energy * forbidden + retained * defect + math.fsum(
        power * (energy - power) for _, power in ranked[1:])
    lower = energy * defect
    upper = defect * (2 * energy - defect)
    tolerance = 128 * 2.0**-52 * energy**2 * len(ranked)
    if not (abs(energy - retained - defect) <= 1e-12 * energy
            and abs(energy**2 - allowed_squared - quartic) <= tolerance
            and lower - tolerance <= quartic <= upper + tolerance):
        raise ValueError("Radial power identity or quartic bound failed")
    radial = {
        "s_range": [grid[0], grid[-1]], "common_primitive_m_n": best,
        "E_T2": energy, "W_T2": retained, "D_T2": defect,
        "forbidden_power_T2": forbidden, "sum_allowed_W_h_squared_T4": allowed_squared,
        "P_T4": quartic, "ED_T4": lower, "D_times_2E_minus_D_T4": upper,
        "captured_fraction": retained / energy, "integral_B00_squared_T2": mean_power,
        "rms_relative": math.sqrt(defect / mean_power), "allowed_line_count": len(ranked),
        "leading_line_integrals_T2": [
            {"primitive_m_n": key, "W_h": power} for key, power in ranked[:5]],
    }
    return radial, rows


def load_inputs(paths):
    """Read each pinned public input and verify both content identifiers."""
    manifest = json.loads((HERE / "spectrum-inputs.json").read_text(encoding="utf-8"))
    if paths and len(paths) != len(manifest["sources"]):
        raise ValueError("Supply all three files in manifest order, or omit them to download")
    for i, source in enumerate(manifest["sources"]):
        if paths:
            data = Path(paths[i]).read_bytes()
        else:
            with urlopen(source["source_url"], timeout=90) as response:
                data = response.read(source["bytes"] + 1)
        if len(data) != source["bytes"] or hashlib.sha256(data).hexdigest() != source["sha256"]:
            raise ValueError(f"Content verification failed for {source['id']}")
        prefix = f"blob {len(data)}\0".encode("ascii")
        if hashlib.sha1(prefix + data).hexdigest() != source["git_blob_sha1"]:
            raise ValueError(f"Git blob ID mismatch for {source['id']}")
        yield source, data


def compare_with_reference(actual, reference):
    if actual["id"] != reference["id"]:
        raise ValueError(f"Reference order changed for {actual['id']}")
    if len(actual["rows"]) != len(reference["rows"]):
        raise ValueError(f"Surface count changed for {actual['id']}")
    if list(actual["radial"]["common_primitive_m_n"]) != reference["radial"]["common_primitive_m_n"]:
        raise ValueError(f"Best common line changed for {actual['id']}")
    for key in ("E_T2", "W_T2", "D_T2", "P_T4", "captured_fraction",
                "integral_B00_squared_T2", "rms_relative"):
        if not math.isclose(actual["radial"][key], reference["radial"][key], rel_tol=1e-10):
            raise ValueError(f"Benchmark quantity {key} changed for {actual['id']}")
    for row, expected in zip(actual["rows"], reference["rows"]):
        if list(row["primitive_m_n"]) != expected["primitive_m_n"] or row["mode_count"] != expected["mode_count"]:
            raise ValueError(f"Surface spectrum changed for {actual['id']} at s={row['s']}")
        for key in ("s", "B00_T", "total_nonconstant_power_T2", "best_line_power_T2",
                    "excluded_m0_power_T2", "defect_power_T2", "rms_relative"):
            if not math.isclose(row[key], expected[key], rel_tol=1e-10, abs_tol=1e-16):
                raise ValueError(f"Surface quantity {key} changed for {actual['id']} at s={row['s']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", metavar="INPUT", nargs="*",
                        help="Three local files in manifest order. Omit to download.")
    args = parser.parse_args()
    reference = json.loads((HERE / "spectrum-results.json").read_text(encoding="utf-8"))
    cases = []
    for (source, data), expected in zip(load_inputs(args.paths), reference["cases"]):
        read = read_boozmn if source["format"] == "netcdf_classic" else read_geiger
        periods, aspect, has_sine, surfaces = read(data)
        radial, rows = radial_summary(surfaces, periods)
        result = {"id": source["id"], "periods": periods, "aspect_ratio": aspect,
                  "has_sine_spectrum": has_sine, "radial": radial, "rows": rows}
        compare_with_reference(result, expected)
        cases.append(result)
    if len(cases) != 3:
        raise ValueError("Expected all three benchmark cases")
    print(json.dumps({"cases": cases}, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

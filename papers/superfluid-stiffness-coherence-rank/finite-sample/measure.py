"""Finite periodic arrays with identical wire and junction histograms.

Use a fixed number of Wolff moves per measurement. A separate pilot determines
that number. Periodic-box values are finite-size observables throughout.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean, stdev
import subprocess


MOMENTS = ("cx", "cy", "jx2", "jy2", "q0", "q1")


def seed(*keys):
    name = "|".join(map(str, ("stiffness-crossed-layout-v1", *keys)))
    return int.from_bytes(hashlib.sha256(name.encode()).digest()[:8], "big")


def call(binary, *args):
    return subprocess.check_output([binary, *map(str, args)], text=True).strip()


def bessel(n, x):
    term = (x / 2) ** n / math.factorial(n)
    total = term
    for k in range(1, 201):
        term *= x * x / (4 * k * (n + k))
        total += term
        if term <= 1e-18 * total:
            break
    return total


def ring_sum(length, beta_j, cutoff):
    weights = {m: bessel(abs(m), beta_j) / bessel(0, beta_j)
               for m in range(-cutoff, cutoff + 2)}
    sectors = range(-cutoff, cutoff + 1)
    partition = sum(weights[m] ** length for m in sectors)
    return sum(sum(weights[m] ** (length - d) * weights[m + 1] ** d
                   for m in sectors) / partition for d in range(length))


def observables(m, length, temperature):
    xi_sq = m["q0"] / m["q1"] - 1.0
    return {"susceptibility": m["q0"], "spin_square": m["q0"] / (2 * length**2),
            "xi_over_L": math.sqrt(max(0.0, xi_sq)) / (2 * length * math.sin(math.pi / length)),
            "helicity": (m["cx"] + m["cy"] - (m["jx2"] + m["jy2"]) / temperature) / 2}


def pooled(rows, length, temperature):
    means = {key: fmean(row[key] for row in rows) for key in MOMENTS}
    return observables(means, length, temperature)


def zscore(value, se):
    if se == 0:
        return None
    return value / se


def summarize(rows, length, temperature):
    n = len(rows)
    center = pooled(rows, length, temperature)
    jack = [pooled(rows[:i] + rows[i + 1:], length, temperature) for i in range(n)]
    direct = [observables(row, length, temperature) for row in rows]
    half_diffs = []
    for row in rows:
        first = row["first"]
        second = {key: 2 * row[key] - first[key] for key in MOMENTS}
        a = observables(first, length, temperature)
        b = observables(second, length, temperature)
        half_diffs.append({key: a[key] - b[key] for key in center})
    result = {}
    for key, mean in center.items():
        se = stdev(x[key] for x in jack) * (n - 1) / math.sqrt(n)
        h = [x[key] for x,row in zip(direct, rows) if row["hot"]]
        c = [x[key] for x,row in zip(direct, rows) if not row["hot"]]
        delta = [x[key] for x in half_diffs]
        result[key] = {"mean": mean, "se": se,
                       "hot_cold_z": zscore(fmean(h) - fmean(c), math.sqrt(stdev(h)**2 / len(h) + stdev(c)**2 / len(c))),
                       "first_second_z": zscore(fmean(delta), stdev(delta) / math.sqrt(n))}
    return result


def measure(binary, g, length, temperature, pattern, burn, samples, replicas, stream=None, warmup=False):
    label = (g, length, temperature, pattern)
    if stream is not None:
        label += (stream,)
    pilot = seed(*label, "pilot")
    stride = int(call(binary, "pilot", g, length, temperature, pilot, pattern))

    def one(replica):
        start = replica < replicas // 2
        rng = seed(*label, replica)
        values = [float(x) for x in call(binary, "warm-chain" if warmup else "chain", g, length, temperature, rng,
                                        pattern, int(start), stride, burn, samples).split(",")]
        if len(values) != 13 or not all(map(math.isfinite, values)):
            raise RuntimeError("invalid Markov chain observation")
        return {"seed": rng, "hot": start, **dict(zip(MOMENTS, values[:6])),
                "first": dict(zip(MOMENTS, values[6:12])), "mean_cluster": values[12]}

    with ThreadPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(one, range(replicas)))
    return {"layout": pattern, "pilot_seed": pilot, "stride": stride, "burn": burn,
            "samples": samples, "chains": rows, "observables": summarize(rows, length, temperature)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", required=True)
    parser.add_argument("--point", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 0 <= args.point <= 6:
        parser.error("point must be 0 through 6")
    if args.point == 0:
        g, length, temperature = 0.0, 8, 0.6
        burn, samples, replicas = 800, 5000, 12
        patterns = ["aligned"]
    else:
        i = args.point - 1
        g = (1 / 64, 1 / 256)[i // 3]
        length = (32, 64, 128)[i % 3]
        temperature = math.sqrt(g)
        burn, samples, replicas = 1000, 1600, 8
        patterns = ["aligned", "shifted"]
    study = {"point": args.point, "g": g, "L": length, "kBT": temperature,
             "J_high": 32/17, "J_low": 2/17, "leakage": 1/16,
             "rows": [measure(args.binary, g, length, temperature, p, burn, samples, replicas)
                      for p in patterns]}
    if args.point == 0:
        def exact(cutoff):
            return fmean(ring_sum(length, j / temperature, cutoff) for j in (32/17, 2/17))
        ref = exact(32)
        if abs(ref - exact(48)) > 1e-12:
            raise RuntimeError("zero-crossing ring truncation failed")
        est = study["rows"][0]["observables"]["susceptibility"]
        study["decoupled_exact_q0"] = ref
        study["decoupled_z"] = zscore(est["mean"] - ref, est["se"])
        if abs(study["decoupled_z"]) > 6:
            raise RuntimeError("exact independent ring calibration exceeded six standard errors")
    else:
        for obs in ("susceptibility", "xi_over_L", "helicity"):
            a, b = [row["observables"][obs] for row in study["rows"]]
            study.setdefault("aligned_minus_shifted", {})[obs] = {"delta": a["mean"] - b["mean"],
                                                                   "se": math.hypot(a["se"], b["se"])}
    report = json.dumps(study, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
    args.output.write_text(report + "\n")
    print("EXPAND_FINITE_JSON " + report, flush=True)


if __name__ == "__main__":
    main()

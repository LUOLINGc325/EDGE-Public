"""Independent longer chains at two points and a 256-by-256 finite-size extension."""
import argparse
import json
import math
from pathlib import Path
from measure import measure


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", required=True)
    parser.add_argument("--point", required=True, type=int, choices=[2, 3, 7, 8])
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    g, length = {2: (1/64, 64), 3: (1/64, 128),
                 7: (1/64, 256), 8: (1/256, 256)}[args.point]
    temp = math.sqrt(g)
    burn, samples, replicas = (4000, 3200, 8) if length < 256 else (1800, 1600, 8)
    layouts = [measure(args.binary, g, length, temp, pattern, burn, samples, replicas,
                       stream="independent-longer-run-v1") for pattern in ("aligned", "shifted")]
    result = {"point": args.point, "protocol": "longer and larger finite samples",
              "g": g, "L": length, "kBT": temp, "J_high": 32/17, "J_low": 2/17,
              "leakage": 1/16, "rows": layouts}
    report = json.dumps(result, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
    args.output.write_text(report + "\n")
    print("EXPAND_FINITE_JSON " + report, flush=True)


if __name__ == "__main__":
    main()

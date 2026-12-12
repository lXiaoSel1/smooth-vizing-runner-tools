"""Offline replay of a fixed check suite. Each script runs in an isolated Python process."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
MAIN = "L10-P12-D1_2_3-J1_2_3_4_6-phase.json"
SUITE = {
    "smooth": ["phase/independent.py", "phase/replay.py", "moment_samples.py"],
    "vizing": ["replay.py", "vbase_samples.py", "vweight_samples.py",
               "label_samples.py", "vopen_samples.py", "factor_samples.py"],
    "runner": ["overlap/replay.py", "transfer443/replay.py", "independent.py",
               "grid_check.py", "grid_finite_check.py", "grid_large_check.py", "triple_check.py"],
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("track", choices=["all", *SUITE], nargs="?", default="all")
    opt = parser.parse_args()
    manifest = (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for line in manifest:
        expected, name = line.split("  ", 1)
        if sha256((HERE / name).read_bytes()).hexdigest() != expected:
            raise SystemExit("Content differs from snapshot: " + name)
    print("File checks:", len(manifest), flush=True)
    count = 0
    for track, scripts in SUITE.items():
        if opt.track not in ("all", track):
            continue
        for script in scripts:
            file = HERE / track / script
            cmd = [sys.executable, "-I", "-B", "-X", "utf8", str(file)]
            if script == "phase/replay.py":
                cmd.append(str(file.with_name(MAIN)))
            print("\n---", track, script, flush=True)
            subprocess.run(cmd, cwd=HERE, check=True)
            count += 1
    print("\nPASS:", count, "programs. See README.md for the mathematical scope.")

if __name__ == "__main__":
    main()

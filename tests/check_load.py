"""Read JMeter CSV, avoiding double counts of the redirects inside Sign in."""

import csv
import math
import sys
from collections import Counter
from statistics import mean

with open(sys.argv[1], encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
expected = {"Login form": 5, "Sign in": 5, "Dashboard": 50, "Read lesson": 50}
samples = [r for r in rows if r["label"] in expected]
if Counter(r["label"] for r in samples) != expected:
    sys.exit("Incomplete or unexpected test run. Use a new output file.")
failed = [r for r in samples if r["success"] != "true" or r["responseCode"] != "200"]
print("Top-level samples only. Redirects are part of Sign in.")
print("Label              Count   Mean ms   p95 ms  Max ms")
for label in [*expected, "Overall"]:
    numbers = sorted(int(r["elapsed"]) for r in samples if label in (r["label"], "Overall"))
    p95 = numbers[math.ceil(len(numbers) * 0.95) - 1]
    print(f"{label:18s} {len(numbers):5} {mean(numbers):9.1f} {p95:8} {max(numbers):7}")
print(f"Failed samples: {len(failed)} of {len(samples)}")
if failed or p95 > 1000:
    sys.exit("Local target missed. Check assertions and server timing.")
print("PASS: zero failed samples and overall p95 at most 1000 ms.")

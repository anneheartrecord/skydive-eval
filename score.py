"""Validate three game trials and optionally check their local video hashes."""
import csv
import hashlib
import math
from pathlib import Path
import re
import sys


def score(rows, videos=None):
    if [r["trial"] for r in rows] != ["1", "2", "3"]:
        raise ValueError("Expected ordered trials 1, 2, 3")
    seen = set()
    for row in rows:
        if (row["stage"], row["speed"], row["auto_collect"]) != ("tower-100", "1", "off"):
            raise ValueError("Unexpected stage or settings")
        if row["outcome"] not in {"win", "loss", "unresolved"}:
            raise ValueError("Unknown outcome")
        duration = float(row["duration_s"])
        if not math.isfinite(duration) or duration <= 0:
            raise ValueError("Invalid duration")
        digest = row["sha256"]
        if not re.fullmatch("[0-9a-f]{64}", digest) or digest in seen:
            raise ValueError("Missing, malformed or repeated recording hash")
        seen.add(digest)
        if videos:
            path = Path(videos) / f"trial-{row['trial']}.mp4"
            with path.open("rb") as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
                    raise ValueError(f"Recording mismatch: {path.name}")
    return tuple(sum(row["outcome"] == outcome for row in rows) for outcome in ("win", "loss", "unresolved"))


if __name__ == "__main__":
    with Path(__file__).with_name("results.csv").open(newline="") as f:
        wins, losses, unresolved = score(list(csv.DictReader(f)), sys.argv[1] if len(sys.argv) > 1 else None)
    print(f"Confirmed clears: {wins}/3 | losses: {losses} | unresolved: {unresolved}")

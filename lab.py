"""Interactive viewer for Pulse-Guard replay output."""
import csv
import subprocess
from pathlib import Path


def run(path, debounce=5, hold=20, gap=3):
    with open(path) as stream:
        proc = subprocess.run([str(Path(__file__).resolve().with_name('replay')),
                               str(debounce), str(hold), str(gap)],
                              stdin=stream, text=True, capture_output=True, check=True)
    rows = list(csv.DictReader(proc.stdout.splitlines()))
    if not rows:
        raise ValueError("No samples")
    return rows


def events(rows):
    return [(int(row['ms']), row['event']) for row in rows if row['event'] != '-']

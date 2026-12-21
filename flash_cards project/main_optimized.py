"""Optimized core logic: csv module instead of pandas for a tiny word list,
index-based card removal (O(1) swap-pop) instead of list.remove scan.
UI code unchanged in spirit; this file keeps the same behaviour."""
import csv
import random
from pathlib import Path

DATA = Path("data")


def load_records():
    source = DATA / "words_to_learn.csv"
    if not source.exists():
        source = DATA / "french_words.csv"
    with source.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_records(records):
    with (DATA / "words_to_learn.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["French", "English"])
        writer.writeheader()
        writer.writerows(records)


records = load_records()
current_index = None


def next_card():
    global current_index
    current_index = random.randrange(len(records))
    return records[current_index]


def mark_known():
    records[current_index], records[-1] = records[-1], records[current_index]
    records.pop()
    save_records(records)

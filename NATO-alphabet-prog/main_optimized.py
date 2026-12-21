"""Optimized: stdlib csv instead of pandas (no heavy dependency, instant start),
loop instead of recursion on bad input, dict built once."""
import csv

with open("nato_phonetic_alphabet.csv", newline="") as f:
    NATO = {row["letter"]: row["code"] for row in csv.DictReader(f)}

while True:
    word = input("Enter the word: ").upper()
    try:
        print([NATO[ch] for ch in word])
        break
    except KeyError:
        print("Please enter a valid name")

#!/usr/bin/env python3
"""Slice a script into narration chunks of about 10 seconds each.

Usage: slice_script.py script.txt [--max-words 26]
Prints numbered chunks with word counts. Stdlib only.
"""
import argparse
import re
import sys


def sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[.!?…])\s+", text)
    return [p.strip() for p in parts if p.strip()]


def slice_script(text, max_words=26):
    chunks, current = [], []
    count = 0
    for sentence in sentences(text):
        words = len(sentence.split())
        if current and count + words > max_words:
            chunks.append(" ".join(current))
            current, count = [], 0
        current.append(sentence)
        count += words
    if current:
        chunks.append(" ".join(current))
    return chunks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", help="UTF-8 text file with the script")
    parser.add_argument("--max-words", type=int, default=26)
    args = parser.parse_args()
    with open(args.script, encoding="utf-8") as handle:
        text = handle.read()
    chunks = slice_script(text, args.max_words)
    for index, chunk in enumerate(chunks, 1):
        print(f"[{index}/{len(chunks)}] ({len(chunk.split())} words) {chunk}")
    if len(chunks) > 6:
        print(
            f"\nNote: {len(chunks)} chunks exceed the 6-clip limit per "
            "request; generate in parts.",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()

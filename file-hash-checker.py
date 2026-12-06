#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""file-hash-checker: compute a file's hash to verify downloads.

Problem: you downloaded a file and the website lists a SHA-256 checksum
— you need to confirm the file arrived complete and unmodified.
"""

import argparse
import hashlib
import os
import sys

ALGORITHMS = ("md5", "sha1", "sha256", "sha512")


def compute_hash(path, algorithm):
    digest = hashlib.new(algorithm)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(
        description="Compute a file's hash (default: SHA-256).")
    parser.add_argument("file", help="file to hash")
    parser.add_argument("--algorithm", choices=ALGORITHMS, default="sha256",
                        help="hash algorithm (default: sha256)")
    parser.add_argument("--check",
                        help="expected hash: compare and report MATCH/MISMATCH")
    args = parser.parse_args()

    if not os.path.isfile(args.file):
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 1

    value = compute_hash(args.file, args.algorithm)
    if args.check:
        expected = args.check.strip().lower()
        if value == expected:
            print(f"MATCH ({args.algorithm}): {value}")
            return 0
        print(f"MISMATCH ({args.algorithm}):", file=sys.stderr)
        print(f"  expected: {expected}", file=sys.stderr)
        print(f"  actual:   {value}", file=sys.stderr)
        return 1
    print(f"{args.algorithm}: {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

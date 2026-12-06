# file-hash-checker

## The problem
You downloaded a file and the website lists a SHA-256 checksum — you need to confirm the file arrived complete and unmodified.

## What it does
Computes a file's hash (SHA-256 by default; MD5, SHA-1 and SHA-512 also supported). With `--check` it compares the result to an expected hash and reports MATCH or MISMATCH.

## Requirements
- Python 3.8+
- Standard library only

## Usage
```bash
python3 file-hash-checker.py <file> [--algorithm sha256|md5|sha1|sha512] [--check <expected-hash>]
```

## Examples
```bash
python3 file-hash-checker.py download.iso
python3 file-hash-checker.py download.iso --check 9f86d081884c7d659a2feaa0c55ad015
```

## Example output
```
sha256: 9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08
```

## License
MIT

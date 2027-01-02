#!/usr/bin/env python3
"""Compare synthetic or local package metadata with the FairVenue TS2 SDK pins."""

import argparse
import json
import sys
from importlib import metadata

SDK_VERSION = "0.4.15"
SDK = f"fairvenue-schema6-agent {SDK_VERSION}"
PINS = {
    "fairvenue-schema6-agent": SDK_VERSION,
    "PyNaCl": "1.6.2",
    "pycryptodome": "3.24.0",
    "cffi": "2.1.1",
    "pycparser": "3.0",
}


def local_versions():
    versions = {}
    for name in PINS:
        try:
            versions[name] = metadata.version(name) or "unreadable"
        except metadata.PackageNotFoundError:
            versions[name] = "missing"
        except (KeyError, OSError, UnicodeError):
            versions[name] = "unreadable"
    return versions


def report(python_version, versions, *, mode, as_json):
    python_text = ".".join(map(str, python_version))
    rows = [("Python", ">=3.11", python_text, python_version[:2] >= (3, 11))]
    for name, expected in PINS.items():
        installed = versions[name]
        rows.append((name, expected, installed, installed == expected))

    if as_json:
        print(json.dumps({
            "sdk": SDK,
            "mode": mode,
            "match": all(row[-1] for row in rows),
            "checks": [
                {"name": name, "expected": expected, "installed": installed, "match": ok}
                for name, expected, installed, ok in rows
            ],
        }))
    else:
        print(f"{mode.title()} {'metadata check' if mode == 'local' else 'example'} for {SDK}")
        print(f"{'Name':<24} {'Expected':<12} {'Installed':<15} Result")
        for name, expected, installed, matches in rows:
            status = "match" if matches else "review"
            print(f"{name:<24} {expected:<12} {installed:<15} {status}")
    return all(row[-1] for row in rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument(
        "--local", action="store_true",
        help="Read this interpreter's package metadata in place of the synthetic example.",
    )
    parser.add_argument(
        "--json", action="store_true", help="Emit one JSON report for a bot or CI job.",
    )
    args = parser.parse_args(argv)
    if args.local:
        matches = report(sys.version_info[:3], local_versions(), mode="local", as_json=args.json)
        return 0 if matches else 1

    report((3, 12, 0), {**PINS, "cffi": "2.0.0"}, mode="synthetic", as_json=args.json)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

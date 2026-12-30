#!/usr/bin/env python3

import json
import sys
from pathlib import Path


def validate_json_files(repository_path):
    json_files = sorted(repository_path.rglob("*.json"))

    if not json_files:
        print("ERROR: No JSON policy files found.")
        return 1

    failed = 0

    for file_path in json_files:
        try:
            with file_path.open("r", encoding="utf-8") as policy_file:
                json.load(policy_file)

            print(f"PASS: {file_path.relative_to(repository_path)}")

        except (json.JSONDecodeError, OSError) as error:
            print(f"FAIL: {file_path.relative_to(repository_path)} - {error}")
            failed += 1

    print(f"\nValidated {len(json_files)} JSON files.")
    print(f"Passed: {len(json_files) - failed}")
    print(f"Failed: {failed}")

    return 1 if failed else 0


if __name__ == "__main__":
    repository_root = Path(__file__).resolve().parent.parent
    sys.exit(validate_json_files(repository_root))

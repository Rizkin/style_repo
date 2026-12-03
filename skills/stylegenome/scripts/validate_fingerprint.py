"""Validate StyleGenome v1.0 fingerprints against the bundled JSON Schema."""

import argparse
import json
from pathlib import Path
import sys

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError


SCHEMA = Path(__file__).resolve().parents[1] / "references" / "fingerprint-schema-v1.0.json"


def reject_constant(value):
    raise ValueError(f"{value} is outside the JSON number syntax")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), parse_constant=reject_constant)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fingerprints", nargs="+", type=Path)
    args = parser.parse_args()

    try:
        schema = load_json(SCHEMA)
        Draft202012Validator.check_schema(schema)
    except (OSError, ValueError, SchemaError):
        print(f"Could not load a valid schema at {SCHEMA}", file=sys.stderr)
        return 2

    formats = FormatChecker()
    if not {"date", "date-time"}.issubset(formats.checkers):
        print('Install "jsonschema[format]>=4.18,<5" to validate date formats.', file=sys.stderr)
        return 2
    validator = Draft202012Validator(schema, format_checker=formats)
    failed = False
    for path in args.fingerprints:
        try:
            fingerprint = load_json(path)
        except (OSError, ValueError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            failed = True
            continue

        errors = sorted(validator.iter_errors(fingerprint), key=lambda error: error.json_path)
        if errors:
            for error in errors:
                print(f"{path}: {error.json_path}: failed the {error.validator} check", file=sys.stderr)
            failed = True
        else:
            print(f"{path}: valid StyleGenome v1.0 fingerprint")

    return int(failed)


if __name__ == "__main__":
    sys.exit(main())

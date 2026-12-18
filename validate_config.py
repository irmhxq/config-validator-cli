#!/usr/bin/env python3
"""
validate_config.py - Syntax validator for JSON and YAML configuration files.
"""

import json
from pathlib import Path
from sys import argv, exit, stderr
import yaml


def validate_file(file_path_str: str) -> int:
    path = Path(file_path_str)
    ext = path.suffix.lower()

    if ext not in {".json", ".yaml", ".yml"}:
        print(f"[INVALID] {path}: Unsupported file extension.", file=stderr)
        return 1

    try:
        with open(path, "r", encoding="utf-8") as f:
            if ext == ".json":
                json.load(f)
            else:
                list(yaml.safe_load_all(f))
    except (FileNotFoundError, PermissionError, IsADirectoryError) as e:
        print(f"[INVALID] {path}: System error - {e.strerror}", file=stderr)
        return 1
    except UnicodeDecodeError as e:
        print(f"[INVALID] {path}: Encoding error - File is not valid UTF-8 ({e})", file=stderr)
        return 1
    except json.JSONDecodeError as e:
        print(f"[INVALID] {path}: JSON Syntax Error - line {e.lineno}, col {e.colno}: {e.msg}", file=stderr)
        return 1
    except yaml.YAMLError as e:
        print(f"[INVALID] {path}: YAML Syntax Error - {e}", file=stderr)
        return 1
    except Exception as e:
        print(f"[INVALID] {path}: Unexpected error - {e}", file=stderr)
        return 1

    print(f"[VALID] {path}")
    return 0


def main() -> None:
    if len(argv) < 2:
        print("Usage: python validate_config.py <path_to_config_file>", file=stderr)
        exit(2)

    exit_code = validate_file(argv[1])
    exit(exit_code)


if __name__ == "__main__":
    main()

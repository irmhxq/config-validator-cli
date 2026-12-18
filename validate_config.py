import json
import yaml
from sys import argv, exit, stderr
from pathlib import Path

try:
    file = argv[1]
except IndexError:
    print("Error: No argument provided", file = stderr)
    exit(2)

ext = Path(file).suffix.lower()

if ext == ".json":
    try:
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError as e:
        print(f'[INVALID] {file}: {e}', file = stderr)
        exit(1)
    except json.JSONDecodeError as e:
        print(f'[INVALID] {file}: {e}', file = stderr)
        exit(1)
    else:
        print(f"[VALID] {file}")
        exit(0)
elif ext == ".yaml" or ext == ".yml":
    try:
        with open(file, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except FileNotFoundError as e:
        print(f'[INVALID] {file}: {e}', file = stderr)
        exit(1)
    except yaml.YAMLError as e:
        print(f'[INVALID] {file}: {e}', file = stderr)
        exit(1)
    else:
        print(f"[VALID] {file}")
        exit(0)
else:
    print(f'[INVALID] {file}: File extension not supported', file = stderr)
    exit(1)

# Config Validator (`validate_config.py`)

A lightweight, zero-overhead CLI utility designed to validate the syntax and encoding of JSON and YAML configuration files before deployment, CI/CD execution, or local runtime initialization.

## Features

- **Multi-Format Parsing**: Supports `.json`, `.yaml`, and `.yml` configurations out of the box.
- **Robust Exception Handling**: Handles UTF-8 decoding issues, filesystem permission errors, and syntax anomalies cleanly without unhandled stack traces.
- **Multi-Document YAML Support**: Seamlessly parses both single-document and multi-document YAML configurations.
- **CI/CD Ready**: Adheres to standard POSIX exit status codes for integration into automated pipelines.

## Exit Codes

| Exit Code | Description |
|-----------|-------------|
| `0`       | File is valid. |
| `1`       | File syntax error, encoding failure, permission issue, or unsupported file type. |
| `2`       | Missing CLI argument / Invalid usage. |

## Installation

Ensure Python 3.8+ is installed, then install required dependencies:

```bash
pip install pyyaml
```

## Usage
```
python validate_config.py <path-to-file>
```

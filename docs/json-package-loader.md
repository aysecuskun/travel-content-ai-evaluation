# JSON Package Loader

## Purpose

The JSON Package Loader reads an evaluation package from a UTF-8 JSON file and
returns its root object as a Python dictionary. It does not modify, repair, or
silently fill in missing data.

## Controlled loading errors

- `PACKAGE_FILE_NOT_FOUND`: the requested file does not exist.
- `PACKAGE_FILE_UNREADABLE`: the file cannot be read because of an operating-system error.
- `PACKAGE_ENCODING_INVALID`: the file is not valid UTF-8.
- `PACKAGE_JSON_INVALID`: the file content is not valid JSON.
- `PACKAGE_ROOT_INVALID`: valid JSON was supplied, but its root value is not an object.

## Responsibility boundary

The loader only handles file access, text decoding, and JSON parsing. It does
not check required evaluation fields, scenario rules, evidence integrity, Gold
Label isolation, or execution readiness. Those checks remain the responsibility
of the Readiness Validator.

## Example

```python
from ai_eval_automation import load_evaluation_package, validate_evaluation_package

package = load_evaluation_package("examples/minimal-evaluation-package.json")
report = validate_evaluation_package(package)

print(report.to_dict())
```

## Run tests

```bash
python -m pytest
```

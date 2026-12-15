"""Load evaluation packages from JSON files without silently repairing input."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class PackageLoadError(Exception):
    """A controlled error raised when an evaluation package cannot be loaded."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


def load_evaluation_package(path: str | Path) -> dict[str, Any]:
    """Load a UTF-8 JSON evaluation package whose root value must be an object.

    This function only parses the file. Required fields, hashes, scenario rules,
    and execution readiness are checked separately by the Readiness Validator.
    """
    package_path = Path(path)

    try:
        raw_content = package_path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise PackageLoadError(
            "PACKAGE_FILE_NOT_FOUND", f"Evaluation package does not exist: {package_path}"
        ) from exc
    except UnicodeDecodeError as exc:
        raise PackageLoadError(
            "PACKAGE_ENCODING_INVALID", "Evaluation package must be valid UTF-8."
        ) from exc
    except OSError as exc:
        raise PackageLoadError(
            "PACKAGE_FILE_UNREADABLE", f"Could not read evaluation package: {exc}"
        ) from exc

    try:
        package = json.loads(raw_content)
    except (json.JSONDecodeError, ValueError) as exc:
        raise PackageLoadError(
            "PACKAGE_JSON_INVALID", f"Evaluation package is not valid JSON: {exc}"
        ) from exc

    if not isinstance(package, dict):
        raise PackageLoadError(
            "PACKAGE_ROOT_INVALID", "The JSON root value must be an object."
        )

    return package

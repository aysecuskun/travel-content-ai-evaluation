import json

import pytest

from ai_eval_automation.package_loader import PackageLoadError, load_evaluation_package


def test_loads_valid_json_object(tmp_path):
    package = {"evaluation_id": "EVAL-001", "scenarios": []}
    package_path = tmp_path / "package.json"
    package_path.write_text(json.dumps(package), encoding="utf-8")

    assert load_evaluation_package(package_path) == package


def test_accepts_string_path(tmp_path):
    package_path = tmp_path / "package.json"
    package_path.write_text('{"evaluation_id": "EVAL-002"}', encoding="utf-8")

    assert load_evaluation_package(str(package_path)) == {"evaluation_id": "EVAL-002"}


def test_missing_file_returns_controlled_error(tmp_path):
    with pytest.raises(PackageLoadError) as error:
        load_evaluation_package(tmp_path / "missing.json")

    assert error.value.code == "PACKAGE_FILE_NOT_FOUND"


def test_invalid_json_returns_controlled_error(tmp_path):
    package_path = tmp_path / "broken.json"
    package_path.write_text('{"evaluation_id": ', encoding="utf-8")

    with pytest.raises(PackageLoadError) as error:
        load_evaluation_package(package_path)

    assert error.value.code == "PACKAGE_JSON_INVALID"


@pytest.mark.parametrize("json_value", ['[]', '"text"', "42", "true", "null"])
def test_non_object_json_root_is_rejected(tmp_path, json_value):
    package_path = tmp_path / "not-object.json"
    package_path.write_text(json_value, encoding="utf-8")

    with pytest.raises(PackageLoadError) as error:
        load_evaluation_package(package_path)

    assert error.value.code == "PACKAGE_ROOT_INVALID"


def test_invalid_utf8_returns_controlled_error(tmp_path):
    package_path = tmp_path / "invalid-encoding.json"
    package_path.write_bytes(b'{"name": "\xff"}')

    with pytest.raises(PackageLoadError) as error:
        load_evaluation_package(package_path)

    assert error.value.code == "PACKAGE_ENCODING_INVALID"

import pytest

from fixit.jsontools import json_get


def test_json_get_simple():
    assert json_get('{"a":100}', "a") == 100


def test_json_get_nested():
    assert json_get('{"a":{"b":100}}', "a.b") == 100


def test_json_get_string():
    assert json_get('{"name":"Arun"}', "name") == "Arun"


def test_json_get_list_index():
    assert json_get('{"a":[10,20,30]}', "a.1") == 20


def test_json_get_mixed_nested():
    raw = '{"students":[{"name":"Arun"},{"name":"Priya"}]}'
    assert json_get(raw, "students.1.name") == "Priya"


def test_json_get_entire_list():
    assert json_get('{"a":[10,20]}', "a") == [10, 20]


def test_json_get_missing_key():
    with pytest.raises(ValueError, match="Path not found"):
        json_get('{"a":100}', "b")


def test_json_get_invalid_index():
    with pytest.raises(ValueError, match="Path not found"):
        json_get('{"a":[10,20]}', "a.5")


def test_json_get_non_numeric_index():
    with pytest.raises(ValueError, match="Path not found"):
        json_get('{"a":[10,20]}', "a.b")


def test_json_get_scalar_traversal():
    with pytest.raises(ValueError, match="Path not found"):
        json_get('{"a":100}', "a.b")


def test_json_get_invalid_json():
    with pytest.raises(ValueError, match="Invalid JSON"):
        json_get("invalid json", "a")
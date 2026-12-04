"""Translation schema and parity tests."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

COMPONENT = Path(__file__).parents[1] / "custom_components" / "relaytv"
STRINGS = COMPONENT / "strings.json"
TRANSLATIONS = sorted((COMPONENT / "translations").glob("*.json"))
PLACEHOLDER = re.compile(r"\{[^{}]+\}")
LANG_TAG = re.compile(r"^[a-z]{2,3}(-[A-Z][a-z]{3})?(-[A-Z]{2})?$")


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _flatten(data, prefix=""):
    flat = {}
    for key, value in data.items():
        path = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            flat[path] = dict
            flat.update(_flatten(value, path))
        else:
            flat[path] = value
    return flat


def test_strings_match_english() -> None:
    strings = _load(STRINGS)
    assert strings == _load(COMPONENT / "translations" / "en.json")
    assert {"already_configured", "reauth_successful", "reconfigure_successful"} <= set(
        strings.get("config", {}).get("abort", {})
    )


def test_expected_locales_present() -> None:
    names = {p.stem for p in TRANSLATIONS}
    assert {"en", "es", "de", "fr", "pt-BR", "pt", "ja", "pl", "ar", "he"} <= names
    assert "iw" not in names


@pytest.mark.parametrize("path", TRANSLATIONS, ids=lambda p: p.stem)
def test_filename_is_valid_language_tag(path: Path) -> None:
    assert LANG_TAG.match(path.stem)


@pytest.mark.parametrize("path", TRANSLATIONS, ids=lambda p: p.stem)
def test_key_tree_and_placeholders_match(path: Path) -> None:
    source = _flatten(_load(STRINGS))
    target = _flatten(_load(path))
    assert set(target) == set(source)
    for key, expected in source.items():
        actual = target[key]
        if expected is dict:
            assert actual is dict, key
            continue
        assert isinstance(actual, str) and actual.strip(), key
        assert sorted(PLACEHOLDER.findall(actual)) == sorted(
            PLACEHOLDER.findall(expected)
        ), key


def test_services_strings_match_services_yaml_if_present() -> None:
    services = _load(STRINGS).get("services")
    if services is None:
        return
    import yaml

    yaml_services = yaml.safe_load((COMPONENT / "services.yaml").read_text())
    assert set(services) == set(yaml_services)
    for name, spec in services.items():
        assert set(spec.get("fields", {})) <= set(yaml_services[name].get("fields", {}))

from __future__ import annotations

import json
from pathlib import Path

LOCALES_DIR = Path(__file__).resolve().parents[1] / "webapp" / "static" / "locales"


def _load(locale: str) -> dict:
    return json.loads((LOCALES_DIR / f"{locale}.json").read_text(encoding="utf-8"))


def test_supported_locales_share_the_same_keys():
    zh = _load("zh-CN")
    en = _load("en-US")

    assert zh.keys() == en.keys()


def test_locale_values_are_non_empty_and_well_formed():
    for locale in ("zh-CN", "en-US"):
        for key, value in _load(locale).items():
            assert isinstance(value, str) and value, key
            assert "\ufffd" not in value, key

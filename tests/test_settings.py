from __future__ import annotations

import pytest

from orbcalc.settings import Settings, resolve_compute


def test_compute_override_is_applied_without_changing_other_defaults():
    resolved = resolve_compute({}, jobs=2)

    assert resolved["jobs"] == 2
    assert resolved["scan_keep_pct"] == 80
    assert resolved["refine_keep_pct"] == 80


def test_compute_validation_rejects_invalid_values():
    for field, value in [
        ("scan_keep_pct", 0),
        ("refine_keep_pct", 101),
        ("jobs", 0),
        ("era_step_d", 0),
        ("t0_coverage", [1.0, 0.5]),
    ]:
        settings = Settings()
        with pytest.raises(ValueError):
            settings.update({field: value})


def test_network_proxy_default_and_validation():
    assert Settings()["network_proxy"] == ""

    for value in ("127.0.0.1:7890", "http://127.0.0.1:7890",
                  "https://proxy.example:8443", "socks5://127.0.0.1:1080",
                  "socks4://127.0.0.1:1080"):
        settings = Settings()
        settings.update({"network_proxy": value})
        assert settings["network_proxy"] == value

    for value in ("ftp://proxy", "http://",
                  "127.0.0.1:7890 extra", "http://127.0.0.1:notaport"):
        with pytest.raises(ValueError):
            Settings().update({"network_proxy": value})


def test_failed_update_is_transactional():
    settings = Settings()
    original = dict(settings)

    with pytest.raises(ValueError):
        settings.update({"jobs": 0, "era_step_d": 10})

    assert dict(settings) == original

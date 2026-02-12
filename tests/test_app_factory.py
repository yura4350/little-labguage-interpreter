import pytest

from src.core.app_factory import build_app
from src.core.config.schema import AppConfig, WorldConfig, PluginConfig


def make_config(app: str) -> AppConfig:
    return AppConfig(
        app=app,
        language="en",
        world=WorldConfig(),
        program_files=[],
        species=[],
        species_path="",
        home=(0, 0),
        plugin=PluginConfig(name=app, settings={}),
    )


def test_build_app_dispatches_to_matching_builder(monkeypatch):
    called = {}

    def fake_builder(cfg):
        called["app"] = cfg.app
        return ("world", "screen", "view", "controller")

    # patch the registry directly
    import src.core.app_factory as app_factory
    monkeypatch.setitem(app_factory._BUILDERS, "logo", fake_builder)

    result = build_app(make_config("logo"))

    assert called["app"] == "logo"
    assert result == ("world", "screen", "view", "controller")


def test_build_app_is_case_insensitive(monkeypatch):
    called = {}

    def fake_builder(cfg):
        called["app"] = cfg.app
        return ("ok",)

    import src.core.app_factory as app_factory
    monkeypatch.setitem(app_factory._BUILDERS, "logo", fake_builder)

    result = build_app(make_config("LoGo"))

    assert called["app"] == "LoGo"
    assert result == ("ok",)


def test_build_app_unsupported_app_raises():
    cfg = make_config("unknown_app")
    with pytest.raises(ValueError, match="Unsupported app"):
        build_app(cfg)
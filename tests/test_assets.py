from pathlib import Path

from src.core.config.assets import (
    REPO_ROOT,
    resolve_asset_path,
    collect_logo_assets,
    collect_darwin_assets,
    collect_karel_assets,
)
from src.core.config.schema import AppConfig, WorldConfig, PluginConfig


def make_config(app: str, settings):
    return AppConfig(
        app=app,
        language="en",
        world=WorldConfig(width=800, height=600),
        program_files=[],
        species=[],
        species_path="",
        images=[],
        home=(0, 0),
        plugin=PluginConfig(name=app, settings=settings),
    )


def test_resolve_asset_path_joins_to_repo_root():
    raw = "data/assets/logo/car.png"
    resolved = resolve_asset_path(raw)
    expected = str((REPO_ROOT / raw).resolve())
    assert resolved == expected


def test_collect_logo_assets_default_image():
    cfg = make_config(
        "logo",
        {"assets": {"default_image": "data/assets/logo/turtle.png"}},
    )
    assets = collect_logo_assets(cfg)
    assert assets["default_image"] == str((REPO_ROOT / "data/assets/logo/turtle.png").resolve())


def test_collect_logo_assets_no_assets():
    cfg = make_config("logo", {})
    assets = collect_logo_assets(cfg)
    assert assets["default_image"] is None


def test_collect_darwin_assets_default_and_species_images():
    cfg = make_config(
        "darwin",
        {
            "assets": {
                "default_image": "data/assets/darwin/turtle.png",
                "species_images": {
                    "marcher": "data/assets/darwin/car.png",
                    "turner": "data/assets/darwin/cow.png",
                },
            }
        },
    )
    assets = collect_darwin_assets(cfg)
    assert assets["default_image"] == str((REPO_ROOT / "data/assets/darwin/turtle.png").resolve())
    assert assets["species_images"]["marcher"] == str((REPO_ROOT / "data/assets/darwin/car.png").resolve())
    assert assets["species_images"]["turner"] == str((REPO_ROOT / "data/assets/darwin/cow.png").resolve())


def test_collect_darwin_assets_no_species_images():
    cfg = make_config(
        "darwin",
        {"assets": {"default_image": "data/assets/darwin/turtle.png"}},
    )
    assets = collect_darwin_assets(cfg)
    assert assets["species_images"] == {}


def test_collect_karel_assets_normalizes_robot_ids_to_strings():
    cfg = make_config(
        "karel",
        {
            "assets": {
                "default_robot_image": "data/assets/karel/turtle.png",
                "robot_images": {
                    1: "data/assets/karel/cow.png",
                    "2": "data/assets/karel/rocketship.png",
                },
            }
        },
    )
    assets = collect_karel_assets(cfg)
    assert assets["default_robot_image"] == str((REPO_ROOT / "data/assets/karel/turtle.png").resolve())
    assert assets["robot_images"]["1"] == str((REPO_ROOT / "data/assets/karel/cow.png").resolve())
    assert assets["robot_images"]["2"] == str((REPO_ROOT / "data/assets/karel/rocketship.png").resolve())


def test_collectors_empty_when_settings_missing():
    darwin_cfg = make_config("darwin", {})
    karel_cfg = make_config("karel", {})

    assert collect_darwin_assets(darwin_cfg)["default_image"] is None
    assert collect_darwin_assets(darwin_cfg)["species_images"] == {}
    assert collect_karel_assets(karel_cfg)["default_robot_image"] is None
    assert collect_karel_assets(karel_cfg)["robot_images"] == {}
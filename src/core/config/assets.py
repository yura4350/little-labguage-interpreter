from pathlib import Path
from typing import Any, Dict, List

from .schema import AppConfig

REPO_ROOT = Path(__file__).resolve().parents[3]

def resolve_asset_path(raw_path: str) -> str:
    return str((REPO_ROOT / Path(raw_path)).resolve())

def _assets_dict(config: AppConfig) -> Dict[str, Any]:
    settings = config.plugin.settings if isinstance(config.plugin.settings, dict) else {}
    assets = settings.get("assets", {})
    return assets if isinstance(assets, dict) else {}

def collect_logo_assets(config: AppConfig) -> Dict[str, Any]:
    assets = _assets_dict(config)

    default_raw = assets.get("default_image")
    default_image = resolve_asset_path(default_raw) if isinstance(default_raw, str) else None

    return {
        "default_image": default_image,
    }

def collect_darwin_assets(config: AppConfig) -> Dict[str, Any]:
    assets = _assets_dict(config)

    default_raw = assets.get("default_image")
    default_image = resolve_asset_path(default_raw) if isinstance(default_raw, str) else None

    species_images_raw = assets.get("species_images", {})
    species_images = {}

    for species, raw_path in species_images_raw.items():
        species_images[species] = resolve_asset_path(raw_path)

    return {
        "default_image": default_image,
        "species_images": species_images,
    }

def collect_karel_assets(config: AppConfig) -> Dict[str, Any]:
    assets = _assets_dict(config)

    default_raw = assets.get("default_robot_image")
    default_robot_image = resolve_asset_path(default_raw) if isinstance(default_raw, str) else None

    robot_images_raw = assets.get("robot_images", {})
    robot_images: Dict[str, str] = {}
    for robot_id, raw_path in robot_images_raw.items():
        robot_images[str(robot_id)] = resolve_asset_path(raw_path)

    return {
        "default_robot_image": default_robot_image,
        "robot_images": robot_images,
    }
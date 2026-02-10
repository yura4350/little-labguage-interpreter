import json
import os
from typing import Any, Dict, Tuple, List

from .schema import AppConfig, WorldConfig, PluginConfig

DARWIN_DEFAULT_SPECIES_PATH = "data/instruction_examples/darwin/"

def _as_int_tuple(value, key: str) -> Tuple[int, int]:
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError(f"'{key}' must be a list of two ints")
    return int(value[0]), int(value[1])

def _require_key(raw, key: str):
    if key not in raw:
        raise ValueError(f"Missing required key: {key}")
    return raw[key]

def _validate_file_exists(path: str) -> None:
    if path is None:
        return
    if not os.path.exists(path):
        raise FileNotFoundError(f"File does not exist: {path}")

def load_config(path: str) -> AppConfig:
    with open(path, 'r') as f:
        raw = json.load(f)
    
    app = _require_key(raw, "app")
    language = _require_key(raw, "language")

    world_raw = raw.get("world", {})
    world = WorldConfig(
        width = int(world_raw.get("width", 800)),
        height = int(world_raw.get("height", 600)),
    )

    if world.width <= 0 or world.height <=0:
        raise ValueError("World dimensions must be positive")
    
    program_files = raw.get("program_files", [])
    species = raw.get("species", [])
    images = raw.get("images", [])
    home = _as_int_tuple(raw.get("home", [0, 0]), "home")

    species_path = raw.get("species_path")
    if not species_path:
        species_path = DARWIN_DEFAULT_SPECIES_PATH 

    # Validate program files and images
    if not isinstance(program_files, list):
        raise ValueError("'program_files' must be a list")
    if not isinstance(species, list):
        raise ValueError("'species' must be a list")
    if not isinstance(images, list):
        raise ValueError("'images' must be a list")
    
    for program in program_files:
        _validate_file_exists(program)
    for s in species:
        _validate_file_exists(species_path + s + ".txt")
    for img in images:
        _validate_file_exists(img)
    
    plugin_raw = raw.get("plugin", {})
    
    # If plugin is not provided, use the app name as the plugin name, settings are empty
    if plugin_raw is None:
        plugin = PluginConfig(name=app, settings={})
    else:
        plugin = PluginConfig(
            name=plugin_raw.get("name"),
            settings=plugin_raw.get("settings", {}),
        )

    return AppConfig(
        app=app,
        language=language,
        world=world,
        program_files=program_files,
        species=species,
        species_path=species_path,
        images=images,
        home=home,
        plugin=plugin,
    )
    
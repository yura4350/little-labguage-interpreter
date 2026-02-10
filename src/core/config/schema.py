from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

@dataclass(frozen=True)
class WorldConfig:
    width: int = 800
    height: int = 600

@dataclass(frozen=True)
class PluginConfig:
    name: str
    settings: Dict[str, Any]

@dataclass(frozen=True)
class AppConfig:
    app: str
    language: str
    world: WorldConfig
    program_files: List[str]
    species: List[str]
    species_path: str
    images: List[str]
    home: Tuple[int, int]
    plugin: PluginConfig
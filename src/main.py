from __future__ import annotations

import sys
from pathlib import Path

# Make "from src...." imports work when executed as: python src/main.py
if __package__ is None or __package__ == "":
    project_root = Path(__file__).resolve().parents[1]
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))

from src.core.config.loader import load_config
from src.core.app_factory import build_app


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    config_path = project_root / "data/config_examples/darwin/darwin1_es.json"

    config = load_config(str(config_path))
    world, screen, view, controller = build_app(config)
    controller.run(config)
    screen.screen.mainloop()


if __name__ == "__main__":
    main()
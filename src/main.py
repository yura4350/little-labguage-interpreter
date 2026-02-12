import sys
from pathlib import Path

# Allow running as: python src/main.py
if __package__ is None or __package__ == "":
    root = Path(__file__).resolve().parents[1]
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))

from src.core.config.loader import load_config
from src.core.app_factory import build_app

DEFAULT_CONFIG = "data/config_examples/darwin/darwin1_es.json"


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    cfg_arg = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CONFIG
    config_path = Path(cfg_arg)
    if not config_path.is_absolute():
        config_path = root / config_path

    config = load_config(str(config_path))
    world, screen, view, controller = build_app(config)
    controller.run(config)
    screen.screen.mainloop()


if __name__ == "__main__":
    main()
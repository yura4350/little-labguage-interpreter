from src.core.config.schema import AppConfig
from src.logo.builder import build_logo_app
from src.darwin.builder import build_darwin_app
from src.karel.builder import build_karel_app

_BUILDERS = {
    "logo": build_logo_app,
    "darwin": build_darwin_app,
    "karel": build_karel_app
}

def build_app(config: AppConfig):
    app = config.app.lower()
    if app not in _BUILDERS:
        raise ValueError(f"Unsupported app: {config.app}")
    return _BUILDERS[app](config)
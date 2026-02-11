from core.config.schema import AppConfig
from logo.bootstrap import build_logo_app
from darwin.bootstrap import build_darwin_app

_BUILDERS = {
    "logo": build_logo_app,
    "darwin": build_darwin_app,
}

def build_app(config: AppConfig):
    app = config.app.lower()
    if app not in _BUILDERS:
        raise ValueError(f"Unsupported app: {config.app}")
    return _BUILDERS[app](config)
from src.logo.builder import build_logo_app
from src.core.config.schema import AppConfig, WorldConfig, PluginConfig


class DummyScreen:
    def __init__(self, width, height, default_shape=None):
        self.width = width
        self.height = height
        self.default_shape = default_shape


class DummyView:
    def __init__(self, screen):
        self.screen = screen


class DummyController:
    def __init__(self, world, view, language_code="en"):
        self.world = world
        self.view = view
        self.language_code = language_code

def test_build_logo_app_wires_default_shape(monkeypatch):
    monkeypatch.setattr("src.logo.builder.collect_logo_assets", lambda cfg: {"default_image": "/abs/logo.gif"})
    monkeypatch.setattr("src.logo.builder.LogoScreenView", DummyScreen)
    monkeypatch.setattr("src.logo.builder.LogoView", DummyView)
    monkeypatch.setattr("src.logo.builder.LogoController", DummyController)

    cfg = AppConfig(
        app="logo",
        language="en",
        world=WorldConfig(width=640, height=480),
        program_files=[],
        species=[],
        species_path="",
        home=(0, 0),
        plugin=PluginConfig(name="logo", settings={}),
    )

    world, screen, view, controller = build_logo_app(cfg)

    assert screen.width == 640
    assert screen.height == 480
    assert screen.default_shape == "/abs/logo.gif"
    assert controller.world is world
    assert controller.view is view

cfg = AppConfig(
    app="logo",
    language="en",
    world=WorldConfig(width=640, height=480),
    program_files=[],
    species=[],
    species_path="",
    home=(111, -77),
    plugin=PluginConfig(name="logo", settings={}),
)

world, screen, view, controller = build_logo_app(cfg)
t = world.get_active_turtles()[0]
assert t.get_position() == (111, -77)
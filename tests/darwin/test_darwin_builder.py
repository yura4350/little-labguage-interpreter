from src.core.config.schema import AppConfig, WorldConfig, PluginConfig
from src.darwin.builder import build_darwin_app


class DummyScreen:
    def __init__(self, width, height, image_paths=None):
        self.width = width
        self.height = height
        self.image_paths = image_paths or []


class DummyView:
    def __init__(self, screen):
        self.screen = screen


class DummyController:
    def __init__(self, world, view, language_code="en"):
        self.world = world
        self.view = view
        self.language_code = language_code


def test_build_darwin_app_sets_shapes_and_screen_images(monkeypatch):
    # patch dependencies inside builder module
    monkeypatch.setattr("src.darwin.builder.DarwinScreenView", DummyScreen)
    monkeypatch.setattr("src.darwin.builder.DarwinView", DummyView)
    monkeypatch.setattr("src.darwin.builder.DarwinController", DummyController)

    monkeypatch.setattr(
        "src.darwin.builder.collect_darwin_assets",
        lambda cfg: {
            "default_image": "/abs/default.gif",
            "species_images": {"marcher": "/abs/marcher.gif"},
        },
    )

    cfg = AppConfig(
        app="darwin",
        language="en",
        world=WorldConfig(width=800, height=800),
        program_files=[],
        species=[],
        species_path="",
        home=(0, 0),
        plugin=PluginConfig(
            name="darwin",
            settings={
                "creatures": [
                    {"species": "marcher", "pos": [1, 2], "heading": 90, "cursor": 3, "color": "red"},
                    {"species": "turner", "pos": [3, 4], "heading": 180, "cursor": 1, "color": "blue"},
                ]
            },
        ),
    )

    world, screen, view, controller = build_darwin_app(cfg)

    creatures = world.get_creatures()
    assert len(creatures) == 2

    marcher, turner = creatures
    assert marcher.get_shape() == "/abs/marcher.gif"
    assert turner.get_shape() == "/abs/default.gif"  # fallback default
    assert marcher.get_cursor() == 3
    assert turner.get_cursor() == 1

    # default + species image dedup list
    assert screen.image_paths == ["/abs/default.gif", "/abs/marcher.gif"]
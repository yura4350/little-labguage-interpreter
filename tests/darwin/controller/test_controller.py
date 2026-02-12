from src.core.config.schema import AppConfig, WorldConfig, PluginConfig
from src.darwin.controller.darwin_controller import DarwinController


class DummyWorld:
    def __init__(self):
        self.added_programs = []
        self.added_colors = []
        self.lengths_called = 0
        self.colors_called = 0

    def add_program(self, species, commands):
        self.added_programs.append((species, commands))

    def add_color(self, species):
        self.added_colors.append(species)

    def set_creature_program_lengths(self):
        self.lengths_called += 1

    def set_creature_colors(self):
        self.colors_called += 1


class DummyView:
    pass


def test_darwin_controller_run_pipeline(monkeypatch):
    world = DummyWorld()
    view = DummyView()
    controller = DarwinController(world, view)

    lex_calls = []
    monkeypatch.setattr(controller, "lex", lambda path: lex_calls.append(path) or {"tok": 1})
    monkeypatch.setattr(controller, "parse", lambda tokens: ("parsed", tokens))
    monkeypatch.setattr(controller, "build_commands", lambda parsed: ["cmdA", "cmdB"])

    executed = {"called": 0}
    monkeypatch.setattr(controller, "execute", lambda commands, w, v: executed.__setitem__("called", executed["called"] + 1))

    cfg = AppConfig(
        app="darwin",
        language="en",
        world=WorldConfig(),
        program_files=[],
        species=["marcher", "turner"],
        species_path="data/instruction_examples/darwin/",
        home=(0, 0),
        plugin=PluginConfig(name="darwin", settings={}),
    )

    controller.run(cfg)

    assert lex_calls == [
        "data/instruction_examples/darwin/marcher.txt",
        "data/instruction_examples/darwin/turner.txt",
    ]
    assert world.added_programs == [
        ("marcher", ["cmdA", "cmdB"]),
        ("turner", ["cmdA", "cmdB"]),
    ]
    assert world.added_colors == ["marcher", "turner"]
    assert world.lengths_called == 1
    assert world.colors_called == 1
    assert executed["called"] == 1
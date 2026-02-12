from src.logo.controller.logo_controller import LogoController
from src.core.config.schema import AppConfig, WorldConfig, PluginConfig


class DummyWorld:
    def __init__(self):
        self.active_turtle_ids = [1, 2]
        self.current_program = None
        self.current_cmd_index = None
        self.programs = {}

    def set_program(self, tid, commands):
        self.programs[tid] = commands


class DummyView:
    def __init__(self):
        self.draw_calls = 0
        self.update_calls = 0

    def draw(self, world):
        self.draw_calls += 1

    def update(self):
        self.update_calls += 1


def test_logo_controller_execute_sets_program_for_all_active_turtles(monkeypatch):
    world = DummyWorld()
    view = DummyView()
    controller = LogoController(world, view)

    calls = {"steps": None}
    monkeypatch.setattr(controller, "run_steps", lambda w, v, steps: calls.__setitem__("steps", steps))

    cmds = ["c1", "c2", "c3"]
    controller.execute(cmds, world, view)

    assert world.current_program == cmds
    assert world.current_cmd_index == 0
    assert world.programs[1] == cmds
    assert world.programs[2] == cmds
    assert calls["steps"] == 3


def test_logo_controller_run_pipelines_each_program_file(monkeypatch):
    world = DummyWorld()
    view = DummyView()
    controller = LogoController(world, view)

    lexed_paths = []
    monkeypatch.setattr(controller, "lex", lambda p: lexed_paths.append(p) or [("tok", [1])])
    monkeypatch.setattr(controller, "parse", lambda t: t)
    monkeypatch.setattr(controller, "build_commands", lambda t: ["cmd"])
    execute_calls = {"n": 0}
    monkeypatch.setattr(controller, "execute", lambda cmds, w, v: execute_calls.__setitem__("n", execute_calls["n"] + 1))

    cfg = AppConfig(
        app="logo",
        language="en",
        world=WorldConfig(),
        program_files=["a.txt", "b.txt"],
        species=[],
        species_path="",
        home=(0, 0),
        plugin=PluginConfig(name="logo", settings={}),
    )

    controller.run(cfg)

    assert lexed_paths == ["a.txt", "b.txt"]
    assert execute_calls["n"] == 2
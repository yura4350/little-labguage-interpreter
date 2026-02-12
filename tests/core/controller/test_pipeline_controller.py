from src.core.controller.pipeline_controller import PipelineController


class DummyLexer:
    def __init__(self):
        self.last_path = None

    def read_source(self, path):
        self.last_path = path
        return [("TOKEN", 1)]


class DummyFactory:
    def __init__(self):
        self.last_tokens = None

    def build(self, tokens):
        self.last_tokens = tokens
        return ["CMD1", "CMD2"]


class DummyWorld:
    def __init__(self, with_index=True):
        self.step_calls = 0
        if with_index:
            self.current_cmd_index = 0

    def step(self):
        self.step_calls += 1


class DummyView:
    def __init__(self):
        self.draw_calls = 0
        self.update_calls = 0
        self.last_world = None

    def draw(self, world):
        self.draw_calls += 1
        self.last_world = world

    def update(self):
        self.update_calls += 1


class TestPipeline(PipelineController):
    def execute(self, commands, world, view):
        return None

    def run(self, config):
        return None


def test_lex_parse_build_commands_flow():
    lexer = DummyLexer()
    factory = DummyFactory()
    controller = TestPipeline(world=DummyWorld(), view=DummyView(), lexer=lexer, factory=factory)

    tokens = controller.lex("program.txt")
    parsed = controller.parse(tokens)
    commands = controller.build_commands(parsed)

    assert lexer.last_path == "program.txt"
    assert tokens == [("TOKEN", 1)]
    assert parsed == tokens
    assert factory.last_tokens == tokens
    assert commands == ["CMD1", "CMD2"]


def test_run_steps_updates_world_and_view_and_current_cmd_index():
    world = DummyWorld(with_index=True)
    view = DummyView()
    controller = TestPipeline(world=world, view=view, lexer=DummyLexer(), factory=DummyFactory())

    controller.run_steps(world, view, steps=3)

    assert world.step_calls == 3
    assert view.draw_calls == 3
    assert view.update_calls == 3
    assert world.current_cmd_index == 3


def test_run_steps_without_view():
    world = DummyWorld(with_index=False)
    controller = TestPipeline(world=world, view=None, lexer=DummyLexer(), factory=DummyFactory())

    controller.run_steps(world, None, steps=2)

    assert world.step_calls == 2
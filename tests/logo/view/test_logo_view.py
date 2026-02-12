from src.logo.view.logo_view import LogoView


class DummyTurtle:
    def __init__(self, tid, stamp_requested=False):
        self.id = tid
        self.stamp_requested = stamp_requested


class DummyTurtleView:
    def __init__(self):
        self.updated = []
        self.stamped = 0

    def update(self, turtle):
        self.updated.append(turtle.id)

    def stamp(self):
        self.stamped += 1


class DummyScreenView:
    def __init__(self):
        self.views = {}
        self.refresh_calls = 0

    def get_or_create_view(self, turtle_id):
        if turtle_id not in self.views:
            self.views[turtle_id] = DummyTurtleView()
        return self.views[turtle_id]

    def refresh(self):
        self.refresh_calls += 1


class DummyWorld:
    def __init__(self, turtles):
        self._turtles = turtles

    def get_active_turtles(self):
        return self._turtles


def test_logo_view_draw_updates_and_handles_stamp():
    t1 = DummyTurtle(1, stamp_requested=False)
    t2 = DummyTurtle(2, stamp_requested=True)
    world = DummyWorld([t1, t2])

    screen = DummyScreenView()
    view = LogoView(screen)

    view.draw(world)

    assert screen.views[1].updated == [1]
    assert screen.views[2].updated == [2]
    assert screen.views[2].stamped == 1
    assert t2.stamp_requested is False


def test_logo_view_update_refreshes_screen():
    screen = DummyScreenView()
    view = LogoView(screen)

    view.update()

    assert screen.refresh_calls == 1
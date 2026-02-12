from src.darwin.view.darwin_view import DarwinView


class DummyCreature:
    pass


class DummyCreatureView:
    def __init__(self):
        self.updated = []

    def update(self, creature):
        self.updated.append(creature)


class DummyScreenView:
    def __init__(self):
        self.map = {}
        self.refresh_calls = 0

    def get_or_create_view(self, creature):
        key = id(creature)
        if key not in self.map:
            self.map[key] = DummyCreatureView()
        return self.map[key]

    def refresh(self):
        self.refresh_calls += 1


class DummyWorld:
    def __init__(self, creatures):
        self._creatures = creatures

    def get_creatures(self):
        return self._creatures


def test_darwin_view_draw_updates_each_creature_view():
    c1, c2 = DummyCreature(), DummyCreature()
    world = DummyWorld([c1, c2])
    screen_view = DummyScreenView()
    view = DarwinView(screen_view)

    view.draw(world)

    assert screen_view.map[id(c1)].updated == [c1]
    assert screen_view.map[id(c2)].updated == [c2]


def test_darwin_view_update_refreshes_screen():
    screen_view = DummyScreenView()
    view = DarwinView(screen_view)

    view.update()

    assert screen_view.refresh_calls == 1
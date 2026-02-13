from src.core.config.schema import AppConfig
from src.core.config.assets import collect_karel_assets
from src.karel.model.world import KarelWorld
from src.karel.model.tile import SetTile
from src.karel.view.screen_view import KarelScreenView
from src.karel.view.karel_view import KarelView
from src.karel.controller.karel_controller import KarelController
from src.karel.model.robot import Robot


def build_karel_app(config: AppConfig):
    blocksize = config.plugin.settings.get("block_size")
    world = KarelWorld(config.world.width, config.world.height, blocksize)

    karel_assets = collect_karel_assets(config)
    image_paths = []
    if karel_assets["default_robot_image"]:
        image_paths.append(karel_assets["default_robot_image"])
    image_paths = list(dict.fromkeys(image_paths))

    screen = KarelScreenView(
        config.world.width,
        config.world.height,
        image_paths=image_paths,
    )
    view = KarelView(screen)

    robots_cfg = config.plugin.settings.get("robots", [])
    robots: list[Robot] = []
    for robot in robots_cfg:
        id = robot.get("id", 0)
        x = robot.get("start", 0)[0]
        y = robot.get("start", 0)[1]
        direction = robot.get("heading", 0)
        heading = 0
        if direction == "EAST": heading = 0
        if direction == "WEST": heading = 180
        if direction == "NORTH": heading = 90
        if direction == "SOUTH": heading = 270
        bag = robot.get("bag", 0)

        shape = karel_assets["robot_images"].get(str(id))
        if shape is None:
            shape = karel_assets["default_robot_image"] or "triangle"
        shape = "triangle"

        rob = Robot(
            x = x,
            y = y,
            heading=heading,
            color="red",
            shape=shape,
            bag=bag,
            blocksize=blocksize
        )
        robots.append(rob)

    beeps = []
    for beeper in config.plugin.settings.get("beepers"):
        beeps.append((beeper.get("pos")[0], beeper.get("pos")[1]))

    setTiles = []
    for wall in config.plugin.settings.get("walls"):
        pos = wall.get("between")[0]
        op = wall.get("between")[1]

        left = pos[0] - op[0] > 0
        right = pos[0] - op[0] < 0
        up = pos[1] - op[1] < 0
        down = pos[1] - op[1] > 0
        x1 = pos[0]
        x2 = pos[1]
        setTiles.append(SetTile(x, y, up, down, left, right))

    world.set_tiles((robots[0].x, robots[0].y), beeps, setTiles)
    world.add_entity(robots[0])
    controller = KarelController(world, view)
    return world, screen, view, controller
from core.config.loader import load_config
from core.app_factory import build_app

def main():
    config = load_config("data/config_examples/logo/logo1.json")

    world, screen, view, controller = build_app(config)
    controller.run(config)
    screen.screen.mainloop()

if __name__ == "__main__":
    main()
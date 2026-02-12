import pytest
from src.core.config.loader import load_config


def test_load_logo_config():
    cfg = load_config("data/config_examples/logo/logo1.json")
    assert cfg.app == "logo"
    assert cfg.language == "en"
    assert cfg.world.width == 800
    assert cfg.world.height == 600


def test_load_darwin_config():
    cfg = load_config("data/config_examples/darwin/darwin1.json")
    assert cfg.app == "darwin"
    assert cfg.language == "en"
    assert cfg.world.width == 800
    assert cfg.world.height == 800
    # important because species now commonly live in plugin.settings
    assert cfg.species == ["marcher", "turner"]
    assert cfg.species_path == "data/instruction_examples/darwin/"


def test_missing_required_key(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('{"language": "en"}')
    with pytest.raises(ValueError):
        load_config(str(path))


def test_invalid_world(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('{"app":"logo","language":"en","world":{"width":0,"height":-1}}')
    with pytest.raises(ValueError):
        load_config(str(path))


def test_bad_program_file(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text(
        '{"app":"logo","language":"en","program_files":["nope.txt"]}'
    )
    with pytest.raises(FileNotFoundError):
        load_config(str(path))

def test_home_defaults_to_origin_when_missing(tmp_path):
    path = tmp_path / "cfg.json"
    path.write_text(
        '{"app":"logo","language":"en","program_files":[],"world":{"width":800,"height":600}}'
    )
    cfg = load_config(str(path))
    assert cfg.home == (0, 0)

def test_invalid_home_raises(tmp_path):
    path = tmp_path / "bad_home.json"
    path.write_text(
        '{"app":"logo","language":"en","program_files":[],"home":[1],"world":{"width":800,"height":600}}'
    )
    with pytest.raises(ValueError):
        load_config(str(path))
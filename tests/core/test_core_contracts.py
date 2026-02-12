import pytest

from src.core.controller.base_controller import BaseController
from src.core.model.entity_base import EntityBase
from src.core.model.world_base import WorldBase
from src.core.view.view_base import ViewBase
from src.core.exceptions.token_exception import TokenError


def test_token_error_wraps_message():
    err = TokenError("bad token")
    assert "\n\n\tbad token\n" == str(err)


def test_abstract_bases_cannot_be_instantiated():
    with pytest.raises(TypeError):
        BaseController()
    with pytest.raises(TypeError):
        EntityBase()
    with pytest.raises(TypeError):
        WorldBase()
    with pytest.raises(TypeError):
        ViewBase()
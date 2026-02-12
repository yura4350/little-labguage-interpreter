import pytest

from src.core.internationalization.command_language import (
    LanguageLoadError,
    load_command_signatures,
    build_lexeme_to_token,
)
from src.logo.controller.tokens import Token as LogoToken


def test_load_command_signatures_logo_spanish():
    sig = load_command_signatures("logo", "es")
    assert sig["forward"] == "ava"
    assert sig["right"] == "der"
    assert sig["tell"] == "mandar"


def test_load_command_signatures_darwin_chinese():
    sig = load_command_signatures("darwin", "zh")
    assert sig["move"] == "qianjin"
    assert sig["left"] == "zuozhuan"
    assert sig["go"] == "qu"


def test_unsupported_language_code_raises():
    with pytest.raises(LanguageLoadError):
        load_command_signatures("logo", "fr")


def test_build_lexeme_to_token_uses_fallbacks():
    mapping = build_lexeme_to_token(
        app="logo",
        language_code="es",
        canonical_to_token={
            "forward": LogoToken.FORWARD,
            "right": LogoToken.RIGHT,
        },
        fallback_lexemes={"fd": LogoToken.FORWARD},
    )
    assert mapping["ava"] == LogoToken.FORWARD
    assert mapping["der"] == LogoToken.RIGHT
    assert mapping["fd"] == LogoToken.FORWARD
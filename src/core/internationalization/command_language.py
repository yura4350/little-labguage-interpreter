from pathlib import Path
from typing import Any, Mapping

_LANGUAGE_FILE_BY_CODE = {
    "en": "English.txt",
    "english": "English.txt",
    "es": "Spanish.txt",
    "spanish": "Spanish.txt",
    "zh": "Chinese.txt",
    "chinese": "Chinese.txt",
}

class LanguageLoadError(ValueError):
    """Exception raised when a langyage file cannot be loaded"""
    def __init__(self, message: str):
        super().__init__(message)

def _repo_root() -> Path:
    # src/core/internationalization/command_language.py -> repo root is 4 parents up
    return Path(__file__).resolve().parents[3]

def _language_filename(language_code: str) -> str:
    key = language_code.strip().lower()
    if key not in _LANGUAGE_FILE_BY_CODE:
        supported = ", ".join(sorted(set(_LANGUAGE_FILE_BY_CODE)))
        raise LanguageLoadError(
            f"Unsupported language '{language_code}'. Supported: {supported}"
        )
    return _LANGUAGE_FILE_BY_CODE[key]

def load_command_signatures(app: str, language_code: str) -> dict[str, str]:
    """Loads the commands for a given app and language"""
    language_file = _language_filename(language_code)
    path = _repo_root() / "data" / "languages" / app / language_file

    if not path.exists():
        raise LanguageLoadError(f"Language file not found: {path}")
    
    signatures = {}
    lines = path.read_text(encoding="utf-8").splitlines()

    for line_number, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise LanguageLoadError(f"Invalid mapping at {path}:{line_number}: '{raw}'")

        canonical, translated = [x.strip() for x in line.split("=", 1)]
        if not canonical or not translated:
            raise LanguageLoadError(f"Empty mapping at {path}:{line_number}: '{raw}'")
        
        signatures[canonical.lower()] = translated.lower()
    
    return signatures

def build_lexeme_to_token(
    *,
    app: str,
    language_code: str,
    canonical_to_token: Mapping[str, Any],
    fallback_lexemes: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """
    canonical_to_token keys must match canonical keys in language files,
    e.g. 'forward', 'left', 'ifempty', etc.
    """
    aliases = load_command_signatures(app, language_code)
    lexeme_to_token = {}

    missing = [k for k in canonical_to_token if k not in aliases]
    if missing:
        raise LanguageLoadError(
            f"Missing command mappings for app '{app}', language '{language_code}': {missing}"
        )

    for canonical, token in canonical_to_token.items():
        lexeme = aliases[canonical].lower()
        lexeme_to_token[lexeme] = token

    if fallback_lexemes:
        for lexeme, token in fallback_lexemes.items():
            lexeme_to_token[lexeme.lower()] = token

    return lexeme_to_token
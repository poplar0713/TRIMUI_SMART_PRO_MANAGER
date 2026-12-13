"""Load the additional offline language packs in the same order as the picker."""
import json
from pathlib import Path

EXTRA = {
    "ru": "Русский", "pt": "Português (Brasil)", "vi": "Tiếng Việt", "th": "ไทย",
    "ar": "العربية", "fr": "Français", "de": "Deutsch", "cs": "Čeština",
}
_DIRECTORY = Path(__file__).with_name("locales")
PACKS = {code: json.loads((_DIRECTORY / f"{code}.json").read_text(encoding="utf-8-sig"))
         for code in EXTRA}


def columns(section, base):
    """Look up messages by ID, never by the order of keys in a JSON file."""
    return {key: (*values, *(pack[section][key] for pack in PACKS.values()))
            for key, values in base.items()}


def chapters(section, topics):
    result = {}
    for topic, translations in topics.items():
        row = translations.copy()
        for code, pack in PACKS.items():
            title, intro, steps, note = pack[section][topic]
            row[code] = title, intro, tuple(map(tuple, steps)), note
        result[topic] = row
    return result

"""Offline, language-independent topic IDs for the original TG5040."""
from ..translations import chapters
from .basics import TOPICS as BASICS
from .games import TOPICS as GAMES
from .extras import TOPICS as EXTRAS

TOPICS = {**BASICS, **GAMES, **EXTRAS}
TOPICS = chapters("handheld", TOPICS)
GROUPS = (
    ("basics", ("start", "keys", "language", "favorites", "saves", "power")),
    ("storage", ("usb", "library", "card")),
    ("play", ("retroarch", "psp", "ds", "discs")),
    ("connect", ("wireless", "multiplayer", "streaming")),
    ("help", ("crossmix", "update", "trouble")),
)
ORDER = tuple(topic for _, topics in GROUPS for topic in topics)

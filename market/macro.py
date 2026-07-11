import json
from pathlib import Path


CONFIG_PATH = (
    Path(__file__).resolve().parent.parent
    / "config"
    / "macro_events.json"
)


def get_macro_events():
    """
    Load macro-economic events from configuration.
    """

    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        return json.load(file)
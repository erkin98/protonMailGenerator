from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal


ActionType = Literal[
    "open_url",
    "wait",
    "hotkey",
    "type",
    "press",
    "click",
    "move",
    "screenshot",
]


@dataclass(frozen=True)
class Config:
    """Parsed config file.

    `actions` is a list of raw dicts validated by `load_config`.
    """

    meta: dict[str, Any]
    settings: dict[str, Any]
    actions: list[dict[str, Any]]


def load_config(path: Path) -> Config:
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Config must be a JSON object.")

    meta = data.get("meta") or {}
    settings = data.get("settings") or {}
    actions = data.get("actions")

    if not isinstance(meta, dict):
        raise ValueError("Config.meta must be an object.")
    if not isinstance(settings, dict):
        raise ValueError("Config.settings must be an object.")
    if not isinstance(actions, list) or not actions:
        raise ValueError("Config.actions must be a non-empty list.")

    for i, action in enumerate(actions):
        if not isinstance(action, dict):
            raise ValueError(f"Action #{i} must be an object.")
        t = action.get("type")
        if t not in (
            "open_url",
            "wait",
            "hotkey",
            "type",
            "press",
            "click",
            "move",
            "screenshot",
        ):
            raise ValueError(f"Action #{i} has unknown type: {t!r}")

    return Config(meta=meta, settings=settings, actions=actions)


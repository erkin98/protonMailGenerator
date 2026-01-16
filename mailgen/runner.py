from __future__ import annotations

import logging
import time
import webbrowser
from pathlib import Path
from typing import Any

from .config import Config


def _require_pyautogui() -> Any:
    try:
        import pyautogui  # type: ignore
    except Exception as e:  # pragma: no cover
        raise RuntimeError(
            "pyautogui is required to execute actions. "
            "Install dependencies with: python -m pip install -r requirements.txt"
        ) from e
    return pyautogui


def run_actions(cfg: Config, *, execute: bool, log: logging.Logger) -> None:
    default_wait = float(cfg.settings.get("default_wait_seconds", 0))

    pyautogui = None
    if execute:
        pyautogui = _require_pyautogui()

    for idx, action in enumerate(cfg.actions):
        t = action["type"]
        log.info("Action %d: %s", idx, t)

        if t == "open_url":
            url = str(action["url"])
            if execute:
                webbrowser.open(url)
            else:
                log.info("[dry-run] would open URL: %s", url)

        elif t == "wait":
            seconds = float(action.get("seconds", default_wait))
            if execute:
                time.sleep(seconds)
            else:
                log.info("[dry-run] would wait %.2fs", seconds)

        elif t == "hotkey":
            keys = action.get("keys")
            if not isinstance(keys, list) or not all(isinstance(k, str) for k in keys):
                raise ValueError("hotkey.keys must be a list of strings")
            if execute:
                assert pyautogui is not None
                pyautogui.hotkey(*keys)
            else:
                log.info("[dry-run] would hotkey: %s", "+".join(keys))

        elif t == "type":
            text = str(action.get("text", ""))
            interval = float(action.get("interval", 0))
            if execute:
                assert pyautogui is not None
                pyautogui.write(text, interval=interval)
            else:
                preview = text if len(text) <= 80 else text[:77] + "..."
                log.info("[dry-run] would type: %r", preview)

        elif t == "press":
            key = str(action["key"])
            presses = int(action.get("presses", 1))
            interval = float(action.get("interval", 0))
            if execute:
                assert pyautogui is not None
                pyautogui.press(key, presses=presses, interval=interval)
            else:
                log.info("[dry-run] would press: %s (x%d)", key, presses)

        elif t == "click":
            x = int(action.get("x"))
            y = int(action.get("y"))
            clicks = int(action.get("clicks", 1))
            button = str(action.get("button", "left"))
            if execute:
                assert pyautogui is not None
                pyautogui.click(x=x, y=y, clicks=clicks, button=button)
            else:
                log.info("[dry-run] would click (%d, %d) %s x%d", x, y, button, clicks)

        elif t == "move":
            x = int(action.get("x"))
            y = int(action.get("y"))
            duration = float(action.get("duration", 0))
            if execute:
                assert pyautogui is not None
                pyautogui.moveTo(x=x, y=y, duration=duration)
            else:
                log.info("[dry-run] would move to (%d, %d) dur=%.2fs", x, y, duration)

        elif t == "screenshot":
            out = Path(str(action.get("path", "output/screenshot.png")))
            if execute:
                assert pyautogui is not None
                out.parent.mkdir(parents=True, exist_ok=True)
                img = pyautogui.screenshot()
                img.save(out)
                log.info("Saved screenshot: %s", out)
            else:
                log.info("[dry-run] would save screenshot: %s", out)

        else:  # should be unreachable due to validation
            raise ValueError(f"Unhandled action type: {t!r}")

        if default_wait > 0 and t not in {"wait"}:
            if execute:
                time.sleep(default_wait)

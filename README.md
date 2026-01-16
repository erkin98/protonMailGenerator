## mailgen (UI automation template)

This repository is now a **generic, config-driven UI automation template** built on `pyautogui`.

- **Safe by default**: runs in **dry-run mode** unless you pass `--execute`.
- **Config-driven**: automation steps are described as JSON “actions”.
- **Cross-platform-ish**: works anywhere `pyautogui` works (GUI environment required).

### Install

```bash
python3 -m pip install -r requirements.txt
```

### Quick start (dry-run)

```bash
python3 -m mailgen --config examples/sample_actions.json
```

### Execute automation (real input)

```bash
python3 -m mailgen --config examples/sample_actions.json --execute
```

### Notes

- **Do not interact with mouse/keyboard while executing** actions, unless the config expects it.
- `pyautogui` can be dangerous if misconfigured. Use `--execute` only when you understand the actions.

### Config format

See `examples/sample_actions.json` for a documented example.

import os
from pathlib import Path

import yaml


def load_config(config_path=None):
    if config_path is None:
        config_path = Path(__file__).resolve().parents[1] / "config.yaml"
    with Path(config_path).open(encoding="utf-8") as file:
        settings = {**os.environ, **yaml.safe_load(file)}
    if os.environ.get("OPENAI_API_KEY"):
        settings["OPENAI_API_KEY"] = os.environ["OPENAI_API_KEY"]
    return settings

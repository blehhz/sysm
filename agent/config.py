import tomllib
import json
import math

from pathlib import Path
from urllib.parse import urlparse


config_path = Path(__file__).resolve().parent / "config.toml"


def load_config():
    try:
        with config_path.open("rb") as file:
            return tomllib.load(file)

    except OSError as error:
        raise RuntimeError(
            f"Could not load configuration: {error}"
        ) from error

    except tomllib.TOMLDecodeError as error:
        raise ValueError(
            f"Invalid TOML configuration: {error}"
        ) from error


def validate_config(config):

    if not isinstance(config, dict):
        raise ValueError("Configuration must be a dictionary")

    required = {
        "master": ["url"],
        "collection": [
            "telemetry_interval",
            "inventory_interval"
        ],
        "network": ["request_timeout"]
    }

    for section, keys in required.items():

        if section not in config:
            raise ValueError(f"Missing section: {section}")

        if not isinstance(config[section], dict):
            raise ValueError(f"{section} must be a dictionary")

        for key in keys:
            if key not in config[section]:
                raise ValueError(
                    f"Missing configuration key: {section}.{key}"
                )

    url = config["master"]["url"]

    if not isinstance(url, str):
        raise ValueError("master.url must be a string")

    parsed_url = urlparse(url)

    if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
        raise ValueError("master.url must be a valid HTTP or HTTPS URL")

    try:
        port = parsed_url.port
    except ValueError:
        raise ValueError("master.url contains an invalid port") from None

    if port is not None and not (1 <= port <= 65535):
        raise ValueError("master.url port must be between 1 and 65535")

    numeric_keys = {
        "telemetry_interval": config["collection"],
        "inventory_interval": config["collection"],
        "request_timeout": config["network"]
    }

    for key, section in numeric_keys.items():

        value = section[key]

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{key} must be a number")

        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError(f"{key} must be finite")

        if value <= 0:
            raise ValueError(f"{key} must be positive")


if __name__ == "__main__":

    try:
        config = load_config()
        validate_config(config)

        print("[INFO] Configuration loaded successfully")
        print(json.dumps(config, indent=4))

    except (RuntimeError, ValueError) as error:
        raise SystemExit(f"[CONFIG ERROR] {error}")

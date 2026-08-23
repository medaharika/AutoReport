from pathlib import Path
import yaml

class ConfigError(ValueError):
    """Raised when a report template is invalid."""

def load_template(path: str | Path) -> dict:
    path = Path(path)
    if not path.exists():
        raise ConfigError(f"Template not found: {path}")
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ConfigError(f"Invalid YAML: {exc}") from exc
    if not isinstance(data, dict):
        raise ConfigError("Template must contain a YAML mapping.")
    validate_template(data)
    return data

def validate_template(data: dict) -> None:
    for key in ("name", "title"):
        if not data.get(key):
            raise ConfigError(f"Template requires '{key}'.")
    if "charts" in data and not isinstance(data["charts"], list):
        raise ConfigError("'charts' must be a list.")
    output = data.get("output", {})
    if output and not isinstance(output, dict):
        raise ConfigError("'output' must be a mapping.")

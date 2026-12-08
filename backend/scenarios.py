"""Which scenarios file to use: FLOWPROOF_SCENARIOS (a name in scenarios/ or a path), default workflows.yaml."""
import os
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load() -> list[dict]:
    f = Path(os.environ.get("FLOWPROOF_SCENARIOS") or "workflows.yaml")
    return yaml.safe_load((f if f.is_absolute() else ROOT / "scenarios" / f).read_text())

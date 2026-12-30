#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = [
    "country_code", "code", "position", "code_type",
    "region_name", "parent_region", "is_active", "notes",
]
POSITIONS = {"prefix", "suffix", "blue_band_right", "embedded"}
TYPES = {"letters", "numbers", "alphanumeric", "mixed"}

def check(path: Path) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise SystemExit(f"{path}: not an array")
    for i, obj in enumerate(data):
        if list(obj) != FIELDS and set(obj) != set(FIELDS):
            raise SystemExit(f"{path}: item {i} fields {list(obj)}")
        if obj["position"] not in POSITIONS:
            raise SystemExit(f"{path}: bad position")
        if obj["code_type"] not in TYPES:
            raise SystemExit(f"{path}: bad code_type")
        if not isinstance(obj["is_active"], bool):
            raise SystemExit(f"{path}: bad is_active")

def main() -> None:
    countries = sorted((ROOT / "data" / "countries").glob("*.json"))
    if not countries:
        raise SystemExit("no country files")
    for path in countries:
        check(path)
        cc = path.stem
        data = json.loads(path.read_text(encoding="utf-8"))
        for obj in data:
            if obj["country_code"] != cc:
                raise SystemExit(f"{path}: country_code mismatch")
        for lang_root in [ROOT / "data", ROOT / "i18n" / "de" / "data", ROOT / "i18n" / "fr" / "data", ROOT / "i18n" / "es" / "data"]:
            check(lang_root / "countries" / f"{cc}.json")
    for rel in ["data/world.json", "data/continents/europe.json", "data/continents/antarctica.json"]:
        check(ROOT / rel)
    print(f"ok: {len(countries)} countries")

if __name__ == "__main__":
    main()

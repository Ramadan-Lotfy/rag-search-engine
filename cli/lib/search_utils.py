
import json
from pathlib import Path


def load_movies() -> dict:
    project_root = Path(__file__).resolve().parents[2]
    movies_path = project_root / "data" / "movies.json"

    with open(movies_path, "r", encoding="utf-8") as file:
        return json.load(file)

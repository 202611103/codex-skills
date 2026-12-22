"""Load the shared PowerPoint and browser scene map."""

import json
import math
from pathlib import Path
from urllib.parse import urlsplit


def check_box(box, size, where):
    if not isinstance(box, list) or len(box) != 4:
        raise ValueError(f"{where}: box must contain x, y, width and height")
    if not all(type(v) in (int, float) and math.isfinite(v) for v in box):
        raise ValueError(f"{where}: box values must be finite numbers")
    x, y, width, height = box
    if min(x, y) < 0 or min(width, height) <= 0 or x + width > size[0] or y + height > size[1]:
        raise ValueError(f"{where}: box must fit inside the canvas")


def load_map(filename):
    data = json.loads(Path(filename).read_text(encoding="utf-8-sig"))
    size = data["size"]
    if len(size) != 2 or not all(type(v) in (int, float) and math.isfinite(v) and v > 0 for v in size):
        raise ValueError("size must contain two positive finite numbers")
    scenes = data["scenes"]
    for value in [data["title"], *(scene["title"] for scene in scenes)]:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("The lesson and each scene require a title")
    start = data.setdefault("start", 1)
    if type(start) is not int or not 1 <= start <= len(scenes):
        raise ValueError("start must identify an existing scene")
    for number, scene in enumerate(scenes, start=1):
        labels = set()
        for item in scene.get("choices", []):
            label = item["label"]
            where = f"Scene {number}, choice {label!r}"
            if not isinstance(label, str) or not label.strip() or label in labels:
                raise ValueError(f"{where}: labels must be nonempty and unique")
            labels.add(label)
            check_box(item["box"], size, where)
            if ("slide" in item) == ("url" in item):
                raise ValueError(f"{where}: set exactly one of slide or url")
            if "slide" in item:
                target = item["slide"]
                if type(target) is not int or not 1 <= target <= len(scenes):
                    raise ValueError(f"{where}: slide does not exist")
            else:
                url = urlsplit(item["url"])
                if url.scheme != "https" or not url.hostname or url.username or url.password:
                    raise ValueError(f"{where}: use an HTTPS URL without embedded credentials")
        for item in scene.get("media", []):
            check_box(item["box"], size, f"Scene {number}, media")
            if not item.get("alt"):
                raise ValueError(f"Scene {number}: media requires alt text")
    pending, reached = [start], set()
    while pending:
        node = pending.pop()
        if node not in reached:
            reached.add(node)
            pending.extend(c["slide"] for c in scenes[node - 1].get("choices", []) if "slide" in c)
    missing = set(range(1, len(scenes) + 1)) - reached
    if missing:
        raise ValueError(f"Unreachable scenes: {sorted(missing)}")
    return data


"""Build an offline, single-file lesson player from a scene map."""

import argparse
import base64
import json
from pathlib import Path

from lesson_map import load_map

TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif"}


def asset_url(root, filename):
    full = (root / filename).resolve()
    if not full.is_relative_to(root) or full.suffix.lower() not in TYPES:
        raise ValueError(f"Expected a local supported image within the scene-map directory: {filename}")
    data = base64.b64encode(full.read_bytes()).decode("ascii")
    return f"data:{TYPES[full.suffix.lower()]};base64,{data}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene_map", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.output.suffix.lower() != ".html" or args.output.resolve() == args.scene_map.resolve():
            raise ValueError("Specify a separate .html output file")
        lesson = load_map(args.scene_map)
        root = args.scene_map.resolve().parent
        for scene in lesson["scenes"]:
            scene["image"] = asset_url(root, scene["image"])
            for media in scene.get("media", []):
                media["file"] = asset_url(root, media["file"])
        template = Path(__file__).resolve().parents[1] / "assets" / "presenter.html"
        data = json.dumps(lesson, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")
        args.output.write_text(template.read_text(encoding="utf-8").replace("__LESSON_DATA__", data), encoding="utf-8")
    except (OSError, TypeError, KeyError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(args.output)


if __name__ == "__main__":
    main()


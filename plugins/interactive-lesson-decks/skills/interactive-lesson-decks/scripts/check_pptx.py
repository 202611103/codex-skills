"""Verify labeled choice destinations in a PPTX against its scene map."""

import argparse
from collections import Counter
from pathlib import Path, PurePosixPath
import posixpath
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

from lesson_map import load_map

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def relationships(package, part):
    path = PurePosixPath(part)
    rel_file = path.parent / "_rels" / (path.name + ".rels")
    if rel_file.as_posix() not in package.namelist():
        return {}
    xml = ET.fromstring(package.read(rel_file.as_posix()))
    return {item.get("Id"): item.attrib for item in xml}


def resolve(part, target):
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(part), target))


def actual_links(package, part, number_by_part, labels):
    doc = ET.fromstring(package.read(part))
    rels = relationships(package, part)
    counted = Counter()
    for node in doc.iter():
        link = node.find(A + "hlinkClick")
        if link is None:
            continue
        name = node.get("name", "").removeprefix("choice: ")
        label = next((item for item in (link.get("tooltip"), name) if item in labels), None)
        if label is None:
            continue
        link_id = link.get(R + "id")
        if link_id not in rels:
            raise ValueError(f"{part}: choice {label!r} has no matching relationship")
        rel = rels[link_id]
        destination = rel["Target"]
        if rel.get("TargetMode") == "External":
            if not rel.get("Type", "").endswith("/hyperlink"):
                raise ValueError(f"{part}: choice {label!r} has an invalid external relationship")
        else:
            target = resolve(part, destination)
            if target not in number_by_part or link.get("action") != "ppaction://hlinksldjump":
                raise ValueError(f"{part}: choice {label!r} does not jump to a known slide")
            destination = number_by_part[target]
        counted[label, destination] += 1
    return counted


def verify(deck, lesson):
    with ZipFile(deck) as package:
        if bad := package.testzip():
            raise ValueError(f"Damaged PPTX entry: {bad}")
        part = "ppt/presentation.xml"
        listing = ET.fromstring(package.read(part)).find(P + "sldIdLst")
        rels = relationships(package, part)
        parts = [resolve(part, rels[i.get(R + "id")]["Target"]) for i in listing]
        if len(parts) != len(lesson["scenes"]):
            raise ValueError(f"Expected {len(lesson['scenes'])} slides, found {len(parts)}")
        number_by_part = dict(zip(parts, range(1, len(parts) + 1)))
        for n, (slide, scene) in enumerate(zip(parts, lesson["scenes"]), start=1):
            choices = scene.get("choices", [])
            keys = {c["label"] for c in choices}
            expected = Counter((c["label"], c.get("slide", c.get("url"))) for c in choices)
            found = actual_links(package, slide, number_by_part, keys)
            if expected != found:
                raise ValueError(f"Slide {n}: missing {list((expected - found).elements())}; unexpected or duplicate {list((found - expected).elements())}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deck", type=Path)
    parser.add_argument("scene_map", type=Path)
    args = parser.parse_args()
    try:
        lesson = load_map(args.scene_map)
        verify(args.deck, lesson)
    except (OSError, BadZipFile, ET.ParseError, TypeError, KeyError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Verified {len(lesson['scenes'])} slides and {sum(len(s.get('choices', [])) for s in lesson['scenes'])} labeled choices")


if __name__ == "__main__":
    main()


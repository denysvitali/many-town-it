"""Report tall buildings missing a model in the six published city regions."""
import json
import math
from pathlib import Path
import re
import sys
import tomllib

import osmium
from shapely.geometry import Polygon
from shapely.ops import polygonize

ROOT = Path(__file__).resolve().parent
CITIES = ("firenze", "genova", "milano", "roma", "trieste", "venezia")


def number(tag):
    match = re.fullmatch(r"(\d+(?:[.,]\d+)?)\s*m?", tag.strip())
    return float(match[1].replace(",", ".")) if match else 0


def candidates(path):
    # Find the ways we need before indexing nodes. A multipolygon can carry
    # all the tags on the relation, with its outer ways completely untagged.
    members = {}
    selected = {}
    entities = osmium.osm.WAY | osmium.osm.RELATION
    keys = osmium.filter.KeyFilter("height", "building:levels")
    for obj in osmium.FileProcessor(path, entities).with_filter(keys):
        tags = obj.tags
        if not any(tags.get(k, "no") != "no" for k in ("building", "building:part")):
            continue
        if number(tags.get("height", "")) < 80 and number(tags.get("building:levels", "")) < 25:
            continue
        if obj.is_way():
            ids = [obj.id]
            key = f"osm:way/{obj.id}"
        else:
            ids = [m.ref for m in obj.members if m.type == "w" and m.role in ("", "outer")]
            key = f"osm:relation/{obj.id}"
        if ids:
            selected[key] = (dict(tags), ids)
            members.update(dict.fromkeys(ids))
    if not members:
        return
    ways = osmium.FileProcessor(path).with_locations("sparse_mem_array")
    ways = ways.with_filter(osmium.filter.EntityFilter(osmium.osm.WAY))
    for way in ways.with_filter(osmium.filter.IdFilter(list(members))):
        members[way.id] = [(n.lat, n.lon) for n in way.nodes]
    for key, (tags, ids) in selected.items():
        lines = [members[i] for i in ids if members[i]]
        for polygon in polygonize(lines):
            yield key, tags, polygon


def tile(lat, lon):
    return (int((lon + 180) / 360 * 16384),
            int((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) * 8192))


def main(regions, extracts):
    tiles = {}
    for city in CITIES:
        region = tomllib.loads((regions / f"{city}.toml").read_text())
        for x, first, last in region["columns"]:
            for y in range(first, last + 1):
                tiles[x, y] = city

    linked = set()
    outlines = []
    for line in (ROOT / "features.jsonl").read_text().splitlines():
        feature = json.loads(line)
        if feature["kind"] == "building" and "model" in feature:
            if not (ROOT / feature["model"]["file"]).is_file():
                raise FileNotFoundError(feature["model"]["file"])
            linked.update(feature.get("same", []))
            outlines.append(Polygon(feature["outline"]).buffer(0))

    checked = set()
    missing = set()
    for path in extracts:
        for key, tags, poly in candidates(path):
            city = tiles.get(tile(poly.centroid.x, poly.centroid.y))
            if not city or key in checked:
                continue
            checked.add(key)
            if key in linked:
                continue
            # Match the builder's majority rule for nested parts only.
            if tags.get("building:part", "no") != "no" and any(
                p.intersection(poly).area > poly.area / 2 for p in outlines
            ):
                continue
            missing.add(key)
            print(city, key, tags.get("name", ""), tags.get("height", "-"),
                  "m,", tags.get("building:levels", "-"), "storeys")
    print(f"{len(checked)} tall buildings and parts checked, {len(missing)} unmatched")
    return int(bool(missing) or not checked)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("Usage: python check_skyline.py REGIONS_IT EXTRACT.osm.pbf [...]")
    sys.exit(main(Path(sys.argv[1]), sys.argv[2:]))

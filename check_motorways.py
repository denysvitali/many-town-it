"""Verify the links between the two GeoJSON layers, region and GLB catalogue."""
import gzip
import json
import math
import tomllib
from collections import Counter
from itertools import pairwise
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def project(lon, lat):
    return ((lon + 180) * 16384 / 360,
            (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) * 8192)


def crossed(points):
    """Check every z14 cell traversed, even between distant tunnel nodes."""
    previous = None
    for lon, lat in points:
        point = project(lon, lat)
        cell = tuple(map(int, point))
        yield cell
        if previous and cell != tuple(map(int, previous)):
            cuts = {0, 1}
            for a, b in zip(previous, point):
                for n in range(int(min(a, b)) + 1, int(max(a, b)) + 1):
                    cuts.add((n - a) / (b - a))
            for lo, hi in pairwise(sorted(cuts)):
                yield tuple(int(a + (b - a) * (lo + hi) / 2)
                            for a, b in zip(previous, point))
        previous = point


def main():
    region = tomllib.loads((ROOT / "motorways.toml").read_text())
    cells = set()
    for x, first, last in region["columns"]:
        assert first <= last
        for y in range(first, last + 1):
            assert (x, y) not in cells
            cells.add((x, y))

    roads = {}
    with gzip.open(ROOT / "highways.geojson.gz") as source:
        for road in json.load(source)["features"]:
            key = road["id"]
            assert key not in roads and road["geometry"]["type"] == "LineString", key
            assert cells.issuperset(crossed(road["geometry"]["coordinates"])), key
            roads[key] = road["properties"]

    stops = json.loads((ROOT / "stops.geojson").read_text())["features"]
    assert len({s["id"] for s in stops}) == len(stops)
    linked = set()
    for stop in stops:
        p = stop["properties"]
        road = roads[p["nearest"]]
        assert road["highway"] == p["road"] and road.get("ref") == p.get("ref"), stop["id"]
        linked.update(p["models"])
        geo = stop["geometry"]
        coords = geo["coordinates"]
        if geo["type"] == "Point":
            coords = [[[coords]]]
        elif geo["type"] == "Polygon":
            coords = [coords]
        else:
            assert geo["type"] == "MultiPolygon"
        for polygon in coords:
            assert cells.issuperset(crossed(polygon[0])), stop["id"]

    models = set()
    with (ROOT / "features.jsonl").open() as catalogue:
        for f in map(json.loads, catalogue):
            key = f["id"]
            if key.startswith("it/motorways/"):
                assert key not in models and (ROOT / f["model"]["file"]).is_file(), key
                assert cells.issuperset(crossed([f["at"][::-1]])), key
                models.add(key)
    assert linked == models, linked ^ models
    print(Counter(r["highway"] for r in roads.values()))
    print(f"{len(cells)} tiles, {len(stops)} stop records, {len(models)} models")


if __name__ == "__main__":
    main()

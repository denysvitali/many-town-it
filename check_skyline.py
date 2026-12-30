"""Report landmarks missing 3D models in the published Italian city regions."""
from collections import Counter
import json
import math
from pathlib import Path
import re
import sys
import tomllib

import osmium
from shapely import LineString, MultiPolygon, Point, Polygon, union_all
from shapely.affinity import scale

ROOT = Path(__file__).resolve().parent
CITIES = ("firenze", "genova", "milano", "roma", "trieste", "venezia")
WIDE = 300
BRIDGES = {"bridge": 60, "crossing": 100, "deck": WIDE}
# The Trieste tile fringe reaches Slovenia. The Geofabrik index and the
# package planner put the Kokoš mast and this building near Sežana in SI.
OUTSIDE_ITALY = {"osm:node/2463081578", "osm:way/1251931176"}
TOWERS = {"tower", "mast", "water_tower", "lighthouse", "chimney", "communications_tower"}
PUBLIC = {"basilica", "cathedral", "church", "castle", "fort", "palace", "stadium",
          "monastery", "synagogue", "mosque", "civic", "public", "train_station"}


def number(tag):
    match = re.fullmatch(r"(\d+(?:[.,]\d+)?)\s*m?", tag.strip())
    return float(match[1].replace(",", ".")) if match else 0


def category(tags):
    """Cheap tag filter before looking up coordinates, including unmeasured structures."""
    name = tags.get("name") or tags.get("name:it") or tags.get("bridge:name")
    documented = any(tags.get(k) for k in ("wikidata", "wikipedia", "heritage"))
    historic = tags.get("historic", "no") != "no"
    made = tags.get("man_made")
    building = tags.get("building", "no")
    height = number(tags.get("height", ""))
    levels = number(tags.get("building:levels", ""))
    structure = building != "no" or tags.get("building:part", "no") != "no"
    if tags.get("location") == "underground" or building in ("construction", "proposed", "tunnel"):
        return None
    if structure and (height >= 70 or levels >= 22):
        return "tall"
    if made == "bridge" or building == "bridge" or tags.get("bridge", "no") != "no":
        if any(tags.get(key) in ("planned", "proposed", "construction", "razed", "demolished", "abandoned")
               for key in ("highway", "railway", "bridge")):
            return None
        if tags.get("historic") == "bridge" or tags.get("bridge:name"):
            return "bridge"
        if made == "bridge" or building == "bridge":
            return "bridge" if name or documented else "deck"
        if name and re.match(r"(ponte|viadotto|passerella|cavalcavia)\b", name, re.I):
            return "crossing"
        if tags.get("highway") or tags.get("railway") or tags.get("waterway"):
            return "deck"

    tower = made in TOWERS or building in TOWERS or tags.get("tower:type")
    if tower and (height >= 50 or (name and documented and historic)):
        return "tower"
    if building == "stadium":
        return "landmark"  # often the name is only on the enclosing sports ground
    if building not in ("no", "courtyard") and documented:
        if (historic or building in PUBLIC or tags.get("tourism") in ("attraction", "museum")
                or tags.get("amenity") == "townhall" or tags.get("importance") == "international"):
            return "landmark"
        return "documented"
    if structure and building != "courtyard":
        return "wide"


def measure(shape):
    # A local tangent plane, with the axes in the catalogue's lat, lon order.
    lat = math.radians(shape.centroid.x)
    k = 1 - 0.00669438 * math.sin(lat)**2
    metres = scale(shape, 110574.28 / k**1.5, 111319.49 * math.cos(lat) / math.sqrt(k))
    if metres.geom_type == "LineString":
        return metres.length, 0
    box = metres.minimum_rotated_rectangle
    if box.geom_type != "Polygon":
        return 0, 0
    a, b, c = list(box.exterior.coords)[:3]
    return max(math.dist(a, b), math.dist(b, c)), metres.area


def reason(tags, kind, shape):
    height = number(tags.get("height", ""))
    levels = number(tags.get("building:levels", ""))
    if kind in ("tower", "tall"):
        if height and (kind == "tower" or height >= 70):
            return f"{kind} {height:g} m"
        return f"{kind} {levels:g} storeys" if levels else "historic tower"
    span, area = measure(shape)
    if kind in BRIDGES:
        return f"bridge {span:.1f} m" if span >= BRIDGES[kind] else None
    if kind == "wide":
        return f"building {span:.1f} m across" if span >= WIDE else None
    volume = area * (height or 3.2 * levels or 15)
    if kind == "documented":
        if span < 200 and volume < 250_000:
            return None
    elif height < 50 and span < 100 and volume < 100_000:
        return None
    if volume > 0:
        return f"landmark {span:.1f} m across, ~{volume:,.0f} m³"


def candidates(path, tiles):
    # libosmium joins relation members, including untagged ways and inner
    # rings. Filter by a nearby vertex before building millions of polygons.
    nearby = {(x + i, y + j) for x, y in tiles
              for i in range(-2, 3) for j in range(-2, 3)}
    keys = ("building", "building:part", "man_made", "bridge", "tower:type")
    data = osmium.FileProcessor(path).with_locations("sparse_mem_array")
    data = data.with_areas(osmium.filter.KeyFilter(*keys))
    for obj in data.with_filter(osmium.filter.KeyFilter(*keys)):
        if obj.is_node():
            if tile(obj.location.lat, obj.location.lon) not in tiles:
                continue
            kind = category(obj.tags)
            if kind in ("tower", "tall"):
                yield f"osm:node/{obj.id}", dict(obj.tags), kind, Point(obj.location.lat, obj.location.lon)
        elif obj.is_way():
            if obj.is_closed() or len(obj.nodes) < 2:
                continue
            if not (obj.tags.get("bridge") or obj.tags.get("man_made") == "bridge"
                    or obj.tags.get("building") == "bridge"):
                continue
            kind = category(obj.tags)
            if kind in BRIDGES and all(n.location.valid() for n in obj.nodes):
                line = LineString([(n.lat, n.lon) for n in obj.nodes])
                yield f"osm:way/{obj.id}", dict(obj.tags), kind, line
        elif obj.is_area():
            first = next(obj.outer_rings(), None)
            if not first or tile(first[0].lat, first[0].lon) not in nearby:
                continue
            kind = category(obj.tags)
            if not kind:
                continue
            rings = [([(n.lat, n.lon) for n in outer], outer) for outer in obj.outer_rings()]
            if kind == "wide":
                # Upper bound on the diagonal, even before longitude correction.
                x, y = zip(*(point for coords, _ in rings for point in coords))
                if math.hypot(max(x) - min(x), max(y) - min(y)) * 112_000 < WIDE:
                    continue
            polygons = [Polygon(coords, [[(n.lat, n.lon) for n in hole]
                                         for hole in obj.inner_rings(outer)])
                        for coords, outer in rings]
            shape = polygons[0] if len(polygons) == 1 else MultiPolygon(polygons)
            source = "way" if obj.from_way() else "relation"
            yield f"osm:{source}/{obj.orig_id()}", dict(obj.tags), kind, shape


def tile(lat, lon):
    return (int((lon + 180) / 360 * 16384),
            int((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) * 8192))


def regions_by_tile(regions):
    tiles = {}
    for city in CITIES:
        region = tomllib.loads((regions / f"{city}.toml").read_text())
        for x, first, last in region["columns"]:
            for y in range(first, last + 1):
                tiles[x, y] = city
    return tiles


def catalogue(root):
    linked = set()
    outlines = []
    decks = set()
    for line in (root / "features.jsonl").read_text().splitlines():
        feature = json.loads(line)
        if "model" not in feature or feature["kind"] not in ("building", "bridge", "other"):
            continue
        path = root / feature["model"]["file"]
        if not path.is_file():
            raise FileNotFoundError(path)
        linked.update(feature.get("same", []))
        if feature["kind"] == "bridge":
            decks.update(feature.get("same", []))
        if feature["kind"] == "building" and "outline" in feature:
            outlines.append(Polygon(feature["outline"], feature.get("holes")).buffer(0))
    return linked, outlines, decks


def surveyed(tiles, extracts):
    structures = {}
    for path in extracts:
        for key, tags, kind, shape in candidates(path, tiles):
            city = tiles.get(tile(shape.centroid.x, shape.centroid.y))
            if not city or key in OUTSIDE_ITALY or key in structures:
                continue
            if reason(tags, kind, shape):
                structures[key] = (city, tags, kind, shape)
    return structures


def uncovered(models, structures):
    linked, outlines, decks = models
    # Several ways can run along one bridge and a route can span adjoining
    # decks. Use mapped deck geometry even for freestanding models, allowing
    # roughly a metre at the parapet.
    bridges = union_all([g for key, (_, _, kind, g) in structures.items()
                         if key in decks and kind in BRIDGES and g.area]).buffer(0.00001)
    for key, (city, tags, kind, shape) in structures.items():
        if key in linked:
            continue
        if kind in BRIDGES and shape.geom_type == "LineString":
            if bridges.intersection(shape).length > shape.length / 2:
                continue
        if tags.get("building:part", "no") != "no" and shape.area:
            if any(p.intersection(shape).area > shape.area / 2 for p in outlines):
                continue
        yield key


def main(regions, extracts):
    models = catalogue(ROOT)
    structures = surveyed(regions_by_tile(regions), extracts)
    missing = list(uncovered(models, structures))
    for key in missing:
        city, tags, kind, shape = structures[key]
        print(city, key, tags.get("bridge:name") or tags.get("name", ""), reason(tags, kind, shape))
    counts = Counter(city for city, *_ in structures.values())
    print(", ".join(f"{city} {counts[city]}" for city in CITIES))
    print(f"{len(structures)} structures and parts checked, {len(missing)} unmatched")
    return int(bool(missing) or not all(counts[city] for city in CITIES))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("Usage: python check_skyline.py REGIONS_IT EXTRACT.osm.pbf [...]")
    sys.exit(main(Path(sys.argv[1]), sys.argv[2:]))

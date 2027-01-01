"""Offline regression tests for the six-city landmark survey."""
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest

from shapely import LineString, Point, box
from shapely.affinity import rotate, scale

from check_skyline import ROOT, catalogue, category, measure, reason, surveyed, tile, uncovered


def metres(shape):
    # Test geometry at the equator in the survey's latitude, longitude order.
    return scale(shape, 1 / 110574.28, 1 / 111319.49, origin=(0, 0))


def required(tags, shape):
    kind = category(tags)
    return bool(kind and reason(tags, kind, metres(shape)))


class SurveyTests(unittest.TestCase):
    def test_height_is_independent_of_bulk(self):
        needle = box(-1, -1, 1, 1)
        self.assertTrue(required({"building:part": "yes", "height": "70,0 m"}, needle))
        self.assertTrue(required({"building": "office", "building:levels": "22"}, needle))
        self.assertFalse(required({"building": "office", "height": "69.9"}, needle))
        self.assertTrue(required({"man_made": "mast", "height": "50"}, Point(0, 0)))
        self.assertTrue(required({"man_made": "tower", "name": "Torre", "historic": "tower",
                                  "wikidata": "Q1"}, needle))

    def test_volume_excludes_courtyards_and_prefers_height(self):
        tags = {"building": "palace", "wikidata": "Q1"}
        block = box(-42, -42, 42, 42)
        self.assertTrue(required(tags, block))  # 84 × 84 × 15 m
        self.assertFalse(required(tags, block.difference(box(-20, -20, 20, 20))))
        self.assertTrue(required(tags | {"building:levels": "5"}, block))
        self.assertFalse(required(tags | {"height": "10", "building:levels": "5"}, block))
        self.assertFalse(required({"building": "office", "wikipedia": "it:Test"}, block))
        self.assertTrue(required({"building": "office", "wikipedia": "it:Test", "height": "36"}, block))

    def test_wide_or_long_with_no_height(self):
        span = rotate(box(-151, -4, 151, 4), 45)
        self.assertAlmostEqual(measure(metres(span))[0], 302, places=3)
        self.assertTrue(required({"building": "yes"}, span))
        self.assertTrue(required({"bridge": "yes", "railway": "rail"}, LineString([(0, 0), (301, 0)])))
        self.assertFalse(required({"bridge": "yes", "railway": "proposed"}, span))
        self.assertTrue(required({"building": "bridge", "name": "Sodo"}, box(-31, -2, 31, 2)))
        self.assertFalse(required({"man_made": "bridge", "name": "Ponte"}, box(-29, -2, 29, 2)))

    def test_shared_decks_and_nested_parts(self):
        footprint = box(0, 0, 1, 1)
        models = ({"deck"}, [footprint], {"deck"})
        data = {
            "deck": ("firenze", {}, "bridge", footprint),
            "on": ("firenze", {}, "crossing", LineString([(0, .5), (1.1, .5)])),
            "across": ("firenze", {}, "crossing", LineString([(-2, .5), (3, .5)])),
            "part": ("firenze", {"building:part": "yes"}, "tall", footprint),
            "whole": ("firenze", {"building": "yes"}, "tall", footprint),
        }
        self.assertEqual(set(uncovered(models, data)), {"across", "whole"})

    def test_extract_includes_nodes_open_ways_and_split_rings(self):
        with TemporaryDirectory() as directory:
            data = Path(directory) / "test.osm"
            data.write_text("""<osm version="0.6">
              <node id="1" lat="43.772" lon="11.252"><tag k="man_made" v="tower"/>
                <tag k="height" v="52"/></node>
              <node id="2" lat="43.774" lon="11.252"/>
              <node id="3" lat="43.774" lon="11.253"/>
              <node id="4" lat="43.772" lon="11.253"/>
              <way id="5"><nd ref="1"/><nd ref="2"/><tag k="bridge" v="yes"/>
                <tag k="name" v="Ponte Nuovo"/></way>
              <way id="6"><nd ref="1"/><nd ref="2"/><nd ref="3"/></way>
              <way id="7"><nd ref="1"/><nd ref="4"/><nd ref="3"/></way>
              <relation id="8">
                <member type="way" ref="6" role="outer"/><member type="way" ref="7" role="outer"/>
                <tag k="type" v="multipolygon"/><tag k="building" v="cathedral"/>
                <tag k="wikidata" v="Q1"/>
              </relation>
            </osm>""")
            found = surveyed({tile(43.773, 11.252): "firenze"}, [data, data])
            self.assertEqual(set(found), {"osm:node/1", "osm:way/5", "osm:relation/8"})

    def test_people_mover_clears_sant_andrea(self):
        # OSM 556222869 and approaches 14336228, 1064859239 in local east/south metres.
        bridge = LineString([(17.4, 5.4), (47.5, 28.7)]).buffer(3)
        path = LineString([(-15.7, -18.4), (-1.6, -9), (16.3, 4.4), (49.2, 29.8),
                           (79.3, 52.9), (96.3, 66.3), (144.9, 104.8), (156.1, 114.4)])
        clearance = bridge.union(path.buffer(1.5))
        data = (ROOT / "models/it/ven/venezia/people-mover-172065179.glb").read_bytes()
        end = 20 + struct.unpack_from("<I", data, 12)[0]
        gltf = json.loads(data[20:end])

        def values(index, fmt):
            accessor = gltf["accessors"][index]
            view = gltf["bufferViews"][accessor["bufferView"]]
            start = end + 8 + view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
            stride = view.get("byteStride", struct.calcsize(fmt))
            return [struct.unpack_from(fmt, data, start + i * stride) for i in range(accessor["count"])]

        for prim in gltf["meshes"][0]["primitives"]:
            vertices = values(prim["attributes"]["POSITION"], "<fff")
            indices = iter(values(prim["indices"], "<H"))
            for triangle in zip(indices, indices, indices):
                points = [vertices[i] for i, in triangle]
                if min(y for x, y, z in points) < 6:
                    footprint = LineString([(x, z) for x, y, z in points]).convex_hull
                    self.assertTrue(clearance.disjoint(footprint), footprint)

    def test_embedded_textures(self):
        # The object viewer can fall back silently to a solid colour.
        paths = list((ROOT / "models").rglob("*.glb"))
        total = sum(p.stat().st_size for p in [*paths, ROOT / "features.jsonl", ROOT / "manifest.json"])
        self.assertLessEqual(total, 500_000_000)
        for path in paths:
            with self.subTest(path=path), path.open("rb") as file:
                file.seek(12)
                length, chunk = struct.unpack("<I4s", file.read(8))
                self.assertEqual(chunk, b"JSON")
                gltf = json.loads(file.read(length))
                size, chunk = struct.unpack("<I4s", file.read(8))
                self.assertEqual(chunk, b"BIN\0")
                start = file.tell()
                used = set()
                for mesh in gltf["meshes"]:
                    for prim in mesh["primitives"]:
                        material = gltf["materials"][prim["material"]]
                        texture = material["pbrMetallicRoughness"].get("baseColorTexture")
                        if not texture:
                            continue
                        attrs = prim["attributes"]
                        coords = gltf["accessors"][attrs["TEXCOORD_0"]]
                        self.assertEqual(coords["type"], "VEC2")
                        self.assertEqual(coords["count"], gltf["accessors"][attrs["POSITION"]]["count"])
                        if coords["componentType"] != 5126:
                            self.assertIn(coords["componentType"], (5121, 5123))
                            self.assertTrue(coords["normalized"])
                        used.add(gltf["textures"][texture["index"]]["source"])
                self.assertTrue(used)
                for index in used:
                    image = gltf["images"][index]
                    view = gltf["bufferViews"][image["bufferView"]]
                    offset = view.get("byteOffset", 0)
                    self.assertLessEqual(offset + view["byteLength"], size)
                    file.seek(start + offset)
                    signature = {"image/jpeg": b"\xff\xd8", "image/png": b"\x89PNG"}[image["mimeType"]]
                    self.assertEqual(file.read(len(signature)), signature)

    def test_city_landmarks_have_meshes_even_when_tags_are_incomplete(self):
        catalogue(ROOT)
        landmarks = {
            "bologna": "torre-degli-asinelli torre-garisenda",
            "pisa": "torre-di-pisa battistero-di-san-giovanni duomo-di-pisa camposanto-monumentale",
            "verona": "arena-di-verona",
            "firenze": "santa-maria-del-fiore cupola-del-brunelleschi campanile-di-giotto "
                       "palazzo-vecchio torre-di-arnolfo galleria-degli-uffizi palazzo-pitti "
                       "ponte-vecchio ponte-santa-trinita",
            "genova": "lanterna ponte-genova-san-giorgio",
            "milano": "duomo-di-milano torre-branca",
            "roma": "colosseo pantheon castel-santangelo ponte-sant-angelo",
            "trieste": "castello-di-miramare faro-della-vittoria",
            "venezia": "torre-dell-orologio ponte-di-rialto ponte-dell-accademia ponte-dei-sospiri santa-maria-della-salute",
        }
        present = set()
        for line in (ROOT / "features.jsonl").read_text().splitlines():
            feature = json.loads(line)
            if "model" not in feature:
                continue
            path = ROOT / feature["model"]["file"]
            with self.subTest(path=path):
                with path.open("rb") as file:
                    magic, version, size, length, chunk = struct.unpack("<4sIII4s", file.read(20))
                    self.assertEqual((magic, version, size, chunk), (b"glTF", 2, path.stat().st_size, b"JSON"))
                    gltf = json.loads(file.read(length))
                    positions = [gltf["accessors"][p["attributes"]["POSITION"]]
                                 for mesh in gltf["meshes"] for p in mesh["primitives"]]
                    for axis in range(3):
                        self.assertGreater(max(p["max"][axis] for p in positions),
                                           min(p["min"][axis] for p in positions))
                    # The map builder clips tiles with a 250 m horizontal margin.
                    # Even one vertex beyond it makes the entire tile fail to build.
                    for axis in (0, 2):
                        for attr in ("min", "max"):
                            self.assertLessEqual(max(abs(p[attr][axis]) for p in positions), 250)
                present.add(tuple(feature["id"].split("/")[-2:]))
        for city, names in landmarks.items():
            for name in names.split():
                self.assertIn((city, name), present)

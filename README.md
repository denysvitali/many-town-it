# many-town-it

[many.town](https://many.town) builds Firenze, Genova, Milano, Roma, Trieste and Venezia from open map data at real-world scale. This package adds original 3D landmarks, from the shops and arches of [Ponte Vecchio](models/it/tos/firenze/ponte-vecchio.glb) to the steel frame of [Torre Branca](models/it/lom/milano/torre-branca.glb) in [Parco Sempione](https://many.town/#45.4744858,9.1729516,233.7,181.2,-21.3).

## Textured landmarks

[![The winged lion and astronomical clock on Torre dell’Orologio in the Many Town object viewer](previews/torre-dell-orologio.webp)](models/it/ven/venezia/torre-dell-orologio.glb)

The [object viewer](https://many.town/objects/) reads surface textures embedded in each GLB. The map uses material colours at a distance and when a tile reaches its texture limit. See [surface credits and modelling limits](SOURCES.md#surface-textures).

| Pisa | Bologna | Verona |
| --- | --- | --- |
| [![Leaning tower with six galleries](previews/torre-di-pisa.webp)](models/it/tos/pisa/torre-di-pisa.glb) | [![Torre degli Asinelli](previews/torre-degli-asinelli.webp)](models/it/emr/bologna/torre-degli-asinelli.glb) | [![Arena di Verona](previews/arena-di-verona.webp)](models/it/ven/verona/arena-di-verona.glb) |
| Torre di Pisa | Asinelli and nearby [Garisenda](models/it/emr/bologna/torre-garisenda.glb) | Arena di Verona |

Pisa, Bologna and Verona have individual landmark models. The municipal survey still covers the six cities above. [Compare nine landmarks in the offline renderer](landmarks.png).

The [city regions](https://github.com/denysvitali/many-town/tree/main/regions/it) cover tiles intersecting the six municipal boundaries, including Venice’s pedestrian islands and mainland districts. The [builder](https://github.com/denysvitali/many-town/blob/main/docs/maps.md#full-municipal-coverage) retains tiles without motor roads.

### Piazza dei Miracoli

![Pisa’s Baptistery, Camposanto, cathedral and Leaning Tower viewed from the south](previews/piazza-dei-miracoli.webp)

From left to right, the [Baptistery](models/it/tos/pisa/battistero-di-san-giovanni.glb), [cathedral](models/it/tos/pisa/duomo-di-pisa.glb) and [Leaning Tower](models/it/tos/pisa/torre-di-pisa.glb) stand in front of the [Camposanto](models/it/tos/pisa/camposanto-monumentale.glb). This offline preview shows the four models without the map’s landscaping.

## Motorways and rest areas

### Three stops on Italy’s autostrade

| A8 · Villoresi Ovest | A4 · Limenella | A1 · La Macchia Est |
| --- | --- | --- |
| [![Three white arches around the glazed rotunda at Villoresi Ovest](previews/villoresi-ovest.webp)](models/it/motorways/autogrill-restaurant-214108591.glb) | [![Limenella’s restaurant bridge with a row of faceted windows](previews/limenella.webp)](models/it/motorways/autogrill-bridge-132019827.glb) | [![Twin masts above the sweeping roof at La Macchia Est](previews/la-macchia-est.webp)](models/it/motorways/autogrill-restaurant-66454467.glb) |
| Three split arches carry the sign above a circular dining room. | A row of polygonal windows looks down on passing traffic. | Cables stretch from two masts to the edges of the canopy. |

Select a render for its GLB file. To turn a model in the **many.town 3D viewer**, open [Prenestina Est](https://many.town/objects/#autogrill-restaurant-219134778) or [Prenestina Ovest](https://many.town/objects/#autogrill-restaurant-321554370).

### Network and coverage

[Highways](highways.geojson.gz) contains 101,268 OpenStreetMap ways across Italy, including motorway and trunk carriageways and their ramps. Unzip it to open the lines in a GIS alongside [the stops](stops.geojson). Both layers use longitude, latitude.

The [stop index](stops.geojson) covers 968 service areas, 720 rest areas and 17 additional food outlets. Each record points to the nearest main road by way ID. The 238 records marked `"autogrill":true` indicate a possible association with the brand. A single location can have multiple records.

The [layout layer](layouts.geojson.gz) adds 29,988 nearby features across 1,669 stop records. It includes mapped building footprints, access roads, paths and parking areas. Join each feature’s `properties.stops` array to the stop IDs. The nearest carriageway for every record is available in the highway layer.

The [catalogue](features.jsonl) includes **90 exterior models linked to 100 stop records**. Ten bridges span both directions. Of the 238 records with an Autogrill flag, 49 have a linked building. Across the full index, 1,605 records have an empty `models` list. Some describe lay-bys with no mapped restaurant.

[View all 90 renders](motorways.jpg) · [Compare each model with its photographic reference](MOTORWAYS.md)

The models are approximations. In many cases the reference shows only the entrance, leaving other elevations and heights uncertain. [Source notes](SOURCES.md#motorways-and-rest-areas) describe the underlying measurements and limitations.

[The region file](motorways.toml) gives the Many Town road builder 9,846 z14 tiles. To build locally, copy it to `regions/it/motorways.toml` in a Many Town checkout and follow the [corridor build instructions](https://github.com/denysvitali/many-town/blob/main/docs/maps.md#motorway-coverage) with `it-motorways@1/308` for the first part. The builder reads the pinned OSM extract. The GeoJSON layers are for lookup and inspection. The region overlaps existing city regions and is left unpublished.

Run `python3 check_motorways.py` with Python 3.11+ to check tile coverage, road references and model links. See [sources and selection limits](SOURCES.md#motorways-and-rest-areas).

## 3D landmark coverage

**Every relevant landmark needs a 3D model.** Include recognizable local landmarks even when measurements are missing. The [automated survey](check_skyline.py) sets a minimum across all six regions. Meeting any one threshold in a row requires a model.

| Mapped structure | When a model is required |
| --- | --- |
| Building or building part | 70 m high, 22 storeys or 300 m across |
| Tower, mast, lighthouse, water tower or chimney | 50 m high, or a named, documented historic tower |
| Bridge | 60 m for a named or documented deck, historic bridge or explicit bridge name. 100 m for a route named Ponte, Viadotto, Passerella or Cavalcavia. 300 m for any other deck or road, rail or water crossing |
| Stadium or documented historic, civic, religious or visitor landmark | 50 m high, 100 m across or 100,000 m³ |
| Other documented building | 200 m across or 250,000 m³ |

A Wikidata, Wikipedia or heritage tag counts as documentation. Width is the longer side of the smallest rotated rectangle around the footprint. Open bridge ways use their path length. Estimated volume is the footprint area excluding courtyards times the mapped height, or 3.2 m per storey, or 15 m when both are missing. These estimates only select candidates for review.

Link each model to its OpenStreetMap objects in `same`. One building can represent nested parts and one deck can carry several routes. The survey checks for more than half of a part’s area or route’s length inside the corresponding modelled footprint. Divide long structures into adjoining sections so every vertex stays within 250 m east or west and 250 m north or south of its model origin. Keep the same OSM reference on each section.

The [workflow](.github/workflows/skyline.yml) runs weekly and on catalogue, model or survey changes. It checks mesh bounds and selected landmarks offline, then scans the latest Geofabrik extracts. Failures identify the city, OSM ID and measurement. Missing map data can hide candidates, and a green audit cannot confirm visibility on the published map.

Run locally with Python 3.11+ and the three Italian extracts on disk.

```sh
python -m pip install osmium==4.4.0 shapely==2.2.0
python -m unittest
python check_skyline.py ../many-town/regions/it centro.osm.pbf nord-ovest.osm.pbf nord-est.osm.pbf
```

## Selected landmarks

[Compare six models with their mapped footprints](preview.png).

| City | 3D model | Map location |
| --- | --- | --- |
| Firenze (Florence) | [Ponte Vecchio](models/it/tos/firenze/ponte-vecchio.glb) | [OpenStreetMap](https://www.openstreetmap.org/relation/5342094) |
| Firenze (Florence) | [Cattedrale di Santa Maria del Fiore](models/it/tos/firenze/santa-maria-del-fiore.glb) and [dome](models/it/tos/firenze/cupola-del-brunelleschi.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/43768260) |
| Firenze (Florence) | [Palazzo Vecchio](models/it/tos/firenze/palazzo-vecchio.glb) and [Torre di Arnolfo](models/it/tos/firenze/torre-di-arnolfo.glb) | [OpenStreetMap](https://www.openstreetmap.org/relation/1461712) |
| Firenze (Florence) | [Campanile di Giotto](models/it/tos/firenze/campanile-di-giotto.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=43.77284905&mlon=11.25569695#map=19/43.77284905/11.25569695) |
| Genova (Genoa) | [Ponte Genova San Giorgio](models/it/lig/genova/ponte-genova-san-giorgio.glb) and [second section](models/it/lig/genova/ponte-genova-san-giorgio-tratto-2.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/776349623) |
| Genova (Genoa) | [Lanterna di Genova](models/it/lig/genova/lanterna.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=44.4045519&mlon=8.9046428#map=19/44.4045519/8.9046428) |
| Milano (Milan) | [Duomo di Milano](models/it/lom/milano/duomo-di-milano.glb) and [central spire](models/it/lom/milano/guglia-maggiore-duomo.glb) | [OpenStreetMap](https://www.openstreetmap.org/relation/18017026) |
| Milano (Milan) | [Arco della Pace](models/it/lom/milano/arco-della-pace.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=45.4756924&mlon=9.1724253#map=19/45.4756924/9.1724253) |
| Milano (Milan) | [Torre al Parco](models/it/lom/milano/torre-al-parco.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/45425086) |
| Roma (Rome) | [Ponte Sant’Angelo](models/it/laz/roma/ponte-sant-angelo.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/134399943) |
| Roma (Rome) | [Colosseo](models/it/laz/roma/colosseo.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=41.8901986&mlon=12.4923196#map=19/41.8901986/12.4923196) |
| Trieste | [Castello di Miramare](models/it/fvg/trieste/castello-di-miramare.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/361092895) |
| Trieste | [Faro della Vittoria](models/it/fvg/trieste/faro-della-vittoria.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=45.6756261&mlon=13.7569915#map=19/45.6756261/13.7569915) |
| Venezia (Venice) | [Ponte dell’Accademia](models/it/ven/venezia/ponte-dell-accademia.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/556239027) |
| Venezia (Venice) | [Campanile di San Marco](models/it/ven/venezia/campanile-di-san-marco.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=45.4340361&mlon=12.33904428#map=19/45.4340361/12.33904428) |
| Venezia (Venice) | [Palazzo Ducale](models/it/ven/venezia/palazzo-ducale.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/138803915) |
| Venezia (Venice) | [Basilica di San Marco](models/it/ven/venezia/basilica-di-san-marco.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/138800932) |
| Venezia (Venice) | [Biblioteca Nazionale Marciana](models/it/ven/venezia/biblioteca-marciana.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/206333242) |
| Venezia (Venice) | [Procuratie Nuove](models/it/ven/venezia/procuratie-nuove.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/138803888) |
| Venezia (Venice) | [Procuratie Vecchie](models/it/ven/venezia/procuratie-vecchie.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/410344923) |
| Venezia (Venice) | [Procuratie Nuovissime](models/it/ven/venezia/ala-napoleonica.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/410344936) |
| Venezia (Venice) | [Torre dell'orologio](models/it/ven/venezia/torre-dell-orologio.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/410344943) |
| Venezia (Venice) | [Colonna di San Marco](models/it/ven/venezia/colonna-di-san-marco.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/430963095) |
| Venezia (Venice) | [Colonna di San Teodoro](models/it/ven/venezia/colonna-di-san-teodoro.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/431003750) |
| Venezia (Venice) | [Pennone sud](models/it/ven/venezia/pennone-sud.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/452881874) |
| Venezia (Venice) | [Pennone centrale](models/it/ven/venezia/pennone-centrale.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/452881879) |
| Venezia (Venice) | [Pennone nord](models/it/ven/venezia/pennone-nord.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/452881884) |
| Venezia (Venice) | [Loggetta del Sansovino](models/it/ven/venezia/loggetta-del-sansovino.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/252637694) |
| Venezia (Venice) | [Ponte di Rialto](models/it/ven/venezia/ponte-di-rialto.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/1287188470) |
| Venezia (Venice) | [Fontego dei Tedeschi](models/it/ven/venezia/fontego-dei-tedeschi.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/138803475) |
| Venezia (Venice) | [Palazzo dei Camerlenghi](models/it/ven/venezia/palazzo-dei-camerlenghi.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/138800761) |
| Venezia (Venice) | [Ca' Ruzzini](models/it/ven/venezia/ca-ruzzini.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/138800413) |
| Venezia (Venice) | [Palazzo Civran](models/it/ven/venezia/palazzo-civran.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/449268089) |
| Venezia (Venice) | [San Nicola da Tolentino](models/it/ven/venezia/san-nicola-da-tolentino.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/138841815) |

Explore [Piazza San Marco](https://many.town/venezia/), [Rialto](https://many.town/#45.4375965,12.3352914,55.1,44.9,-34.5) and [Rio dei Tolentini](https://many.town/#45.4395536,12.3206252,41.3,152.4,-32.1). The Venice layout also places [gondolas](models/it/ven/venezia/gondola.glb) alongside the piers, [lanterns](models/it/ven/venezia/fanale.glb) on the Piazzetta and [café tables](models/it/ven/venezia/caffe.glb) along the arcades.

## Sources and licences

- **Denys Vitali** · Original models for [many-town-it](https://github.com/denysvitali/many-town-it), released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **© OpenStreetMap contributors** · Map data under the [Open Database Licence](https://www.openstreetmap.org/copyright).

See [landmark sources](SOURCES.md) for dimensions, placement and approximate details.

## Checking changes

The [Many Town registry](https://github.com/denysvitali/many-town/blob/main/towns/it.toml) follows `main`. With the [many-town CLI](https://github.com/denysvitali/many-town) on your path, run these commands from this repository to check and preview the package.

```sh
out=$(mktemp -d)
cp -R manifest.json features.jsonl models "$out/"
many-town check "$out"
many-town render "$out" "$out-preview"
```

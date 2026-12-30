# many-town-it

[many.town](https://many.town) builds Firenze, Genova, Milano, Roma, Trieste and Venezia from open map data at real-world scale. In Venice, this package adds fourteen landmarks around [Piazza San Marco](https://many.town/venezia/), five at [Rialto](https://many.town/#45.4375965,12.3352914,55.1,44.9,-34.5) and the church of San Nicola da Tolentino at the bend in [Rio dei Tolentini](https://many.town/#45.4395536,12.3206252,41.3,152.4,-32.1).

The [city regions](https://github.com/denysvitali/many-town/tree/main/regions/it) cover every tile intersecting the six municipal boundaries, including Venice’s pedestrian islands and mainland districts. The [builder](https://github.com/denysvitali/many-town/blob/main/docs/maps.md#full-municipal-coverage) retains tiles without motor roads. It uses mapped building heights and levels where available and estimates missing details.

## Motorways and rest areas

[Highways](highways.geojson.gz) contains 101,268 OpenStreetMap ways across Italy, including motorway and trunk carriageways and their ramps. Unzip it to open the lines in a GIS alongside [the stops](stops.geojson). Both layers use longitude, latitude.

The [stop index](stops.geojson) covers 968 service areas, 720 rest areas and 17 additional food outlets. Each record points to the nearest main road by way ID. The 238 records marked `"autogrill":true` indicate a possible association with the brand. A single location can have multiple records.

The active [catalogue](features.jsonl) includes two A8 restaurants at Lainate. Their shapes were checked against aerial and ground photographs. [Sources and remaining uncertainties](SOURCES.md#motorways-and-rest-areas) describe each reconstruction.

| Building | Modelled details |
| --- | --- |
| [Villoresi Ovest](models/it/motorways/autogrill-restaurant-214108591.glb) | Glazed rotunda, three split arches, suspended ring and open sign frame |
| [Villoresi Est](models/it/motorways/autogrill-restaurant-227760393.glb) | Scalloped canopy, standing seams and tilted skylight |

The other 1,703 records have an empty `models` list. The [earlier template models](https://github.com/denysvitali/many-town-it/tree/c0be7e3/models/it/motorways) are archived in Git. Their façades and heights were generated without site-specific verification.

[The region file](motorways.toml) gives the Many Town road builder 9,846 z14 tiles. To build locally, copy it to `regions/it/motorways.toml` in a Many Town checkout and follow the [corridor build instructions](https://github.com/denysvitali/many-town/blob/main/docs/maps.md#motorway-coverage) with `it-motorways@1/308` for the first part. The builder reads the pinned OSM extract. The GeoJSON layers are for lookup and inspection. The region overlaps existing city regions and is left unpublished.

Run `python3 check_motorways.py` with Python 3.11+ to check tile coverage, road references and model links. See [sources and selection limits](SOURCES.md#motorways-and-rest-areas).

## Skyline coverage

[Torre Branca](models/it/lom/milano/torre-branca.glb) in [Parco Sempione](https://many.town/#45.4744858,9.1729516,233.7,181.2,-21.3) has an open steel frame, spiral stair and observation cabin. The skyline collection also includes the CityLife towers, both towers of Bosco Verticale, Genoa’s Matitone and Rome’s Gazometro.

The [coverage check](check_skyline.py) flags mapped buildings and parts at least **80 m tall or 25 storeys** across the six city regions. Each building gets its own GLB. A model can cover several parts, such as a tower and its aerial. The scan uses explicit height and level tags on closed outlines and multipolygons. It cannot detect buildings missing both tags or establish whether a model is visible on the live map.

The [workflow](.github/workflows/skyline.yml) checks the latest extracts weekly and on changes to the models or catalogue. A failure lists the OSM objects to review. To run it locally with Python 3.11+, install `osmium` and `shapely`, then run this from the package directory with the three Geofabrik extracts on disk.

```sh
python check_skyline.py ../many-town/regions/it centro.osm.pbf nord-ovest.osm.pbf nord-est.osm.pbf
```

## Selected landmarks

![Six Italian landmarks rendered by many-town](preview.png)

| City | 3D model | Map location |
| --- | --- | --- |
| Firenze (Florence) | [Campanile di Giotto](models/it/tos/firenze/campanile-di-giotto.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=43.77284905&mlon=11.25569695#map=19/43.77284905/11.25569695) |
| Genova (Genoa) | [Lanterna di Genova](models/it/lig/genova/lanterna.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=44.4045519&mlon=8.9046428#map=19/44.4045519/8.9046428) |
| Milano (Milan) | [Arco della Pace](models/it/lom/milano/arco-della-pace.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=45.4756924&mlon=9.1724253#map=19/45.4756924/9.1724253) |
| Milano (Milan) | [Torre al Parco](models/it/lom/milano/torre-al-parco.glb) | [OpenStreetMap](https://www.openstreetmap.org/way/45425086) |
| Roma (Rome) | [Colosseo](models/it/laz/roma/colosseo.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=41.8901986&mlon=12.4923196#map=19/41.8901986/12.4923196) |
| Trieste | [Faro della Vittoria](models/it/fvg/trieste/faro-della-vittoria.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=45.6756261&mlon=13.7569915#map=19/45.6756261/13.7569915) |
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

The Venice layout also places [gondolas](models/it/ven/venezia/gondola.glb) alongside the piers, [lanterns](models/it/ven/venezia/fanale.glb) on the Piazzetta and [café tables](models/it/ven/venezia/caffe.glb) along the arcades.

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

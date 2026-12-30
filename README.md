# many-town-it

[many.town](https://many.town) builds Firenze, Genova, Milano, Roma, Trieste and Venezia from open map data at real-world scale. This package adds landmarks in each city, including ten around [Piazza San Marco](https://many.town/venezia/) in Venice.

The [city regions](https://github.com/denysvitali/many-town/tree/main/regions/it) cover every tile intersecting the six municipal boundaries, including Venice’s pedestrian islands and mainland districts. The [builder](https://github.com/denysvitali/many-town/blob/main/docs/maps.md#full-municipal-coverage) retains tiles without motor roads. It uses mapped building heights and levels where available and estimates missing details.

![Six Italian landmarks rendered by many-town](preview.png)

| City | 3D model | Map location |
| --- | --- | --- |
| Firenze (Florence) | [Campanile di Giotto](models/it/tos/firenze/campanile-di-giotto.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=43.77284905&mlon=11.25569695#map=19/43.77284905/11.25569695) |
| Genova (Genoa) | [Lanterna di Genova](models/it/lig/genova/lanterna.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=44.4045519&mlon=8.9046428#map=19/44.4045519/8.9046428) |
| Milano (Milan) | [Arco della Pace](models/it/lom/milano/arco-della-pace.glb) | [OpenStreetMap](https://www.openstreetmap.org/?mlat=45.4756924&mlon=9.1724253#map=19/45.4756924/9.1724253) |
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

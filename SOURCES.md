# Landmark sources

The models are architectural interpretations. Each entry describes the references and the details that were approximated.

## Surface textures

The GLBs embed colour maps derived from [Poly Haven’s CC0 assets](https://polyhaven.com/license). The scans supply generic surface detail. Their colours were adjusted to work with each model’s existing material tints. Scales and repetitions are approximate.

- Amal Kumar · [Clay Roof Tiles](https://polyhaven.com/a/clay_roof_tiles), [Painted Plaster Wall](https://polyhaven.com/a/painted_plaster_wall)
- Rob Tuytel · [Roof Slates 02](https://polyhaven.com/a/roof_slates_02), [White Sandstone Blocks 02](https://polyhaven.com/a/white_sandstone_blocks_02), [Marble 01](https://polyhaven.com/a/marble_01), [Asphalt 02](https://polyhaven.com/a/asphalt_02), [Wood Planks Grey](https://polyhaven.com/a/wood_planks_grey), [Metal Plate 02](https://polyhaven.com/a/metal_plate_02)
- Dimitrios Savva and Rob Tuytel · [Brick Wall 001](https://polyhaven.com/a/brick_wall_001)
- Dimitrios Savva and Dario Barresi · [Brushed Concrete 2](https://polyhaven.com/a/brushed_concrete_2)
- eye-candy.xyz · [Stone Wall 03](https://polyhaven.com/a/stone_wall_03)

The Colosseo uses separate patterns for pitted travertine, tufa and thin brick courses. At San Marco the metal seams follow the domes and the bell tower shares the basilica’s brick and sheet textures. The Torre di Pisa and Campanile di Giotto use veined marble with separate finishes for the cut blocks and mouldings. These interpretations combine procedural variation with additional CC0 scans from Poly Haven.

- Charlotte Baglioni · [Stone Tile Wall](https://polyhaven.com/a/stone_tile_wall)
- Rob Tuytel · [Brick Wall 11](https://polyhaven.com/a/brick_wall_11), [Sandstone Cracks](https://polyhaven.com/a/sandstone_cracks), [Sandstone Blocks 05](https://polyhaven.com/a/sandstone_blocks_05)
- Amal Kumar · [Marble Rock 01](https://polyhaven.com/a/marble_rock_01), [Marble Rock 02](https://polyhaven.com/a/marble_rock_02)

The Torre dell’Orologio in Venezia uses an AI-generated architectural study for the colour and relief of the lion, Madonna and astronomical dial. The 24-hour ring, clock hand, balustrades, figures and bell have separate geometry. The ornament, time displays, rear elevation and pose of the figures are interpretations.

## Pisa, Bologna and Verona

Footprints and mapped names come from OpenStreetMap, retrieved on 31 December 2026 and 1 January 2027. © OpenStreetMap contributors, [ODbL 1.0](https://www.openstreetmap.org/copyright).

- [Torre di Pisa](https://www.openstreetmap.org/relation/12982355) · The model follows the circular base and mapped height. The southward lean, six galleries, capitals and bell chamber are approximate.
- [Battistero di San Giovanni](https://www.openstreetmap.org/way/22945162) · The circular footprint and height follow the mapped chapel. The dome combines a tiled western half and a lead eastern half. The arcades, pinnacles and lantern are approximate.
- [Cattedrale di Santa Maria Assunta](https://www.openstreetmap.org/way/22945163) · The nave, transepts, apses and oval dome follow the footprint and mapped building parts. The façade galleries and marble bands are inferred.
- [Camposanto Monumentale](https://www.openstreetmap.org/relation/154289) · Both rings locate the cloister and its open court. The roof pitch, bays and portals are approximate. The three models reuse the tower’s marble texture with procedural roof finishes. This [aerial view of Piazza dei Miracoli](https://www.obletsvet.cz/pruvodce/italie/pisa/piazza-dei-miracoli) informed their roof shapes and colours.
- [Torre del Leone](https://www.openstreetmap.org/way/208160432) and [Torre di Santa Maria](https://www.openstreetmap.org/way/208160433) follow the mapped towers. The [Porta del Leone](https://www.openstreetmap.org/node/2268215250) model includes the stretch of [city wall](https://www.openstreetmap.org/way/302682353) between them. The [city’s description](https://turismo.pisa.it/luogo/torre-santa-maria) and [gate photograph](https://media.zonzofox.com/cities/pisa/geoplaces/poi/800x400/pisa-porta-del-leone.jpg) informed the lean, brick battlements, closed gate and stone lion. These details and the procedural masonry are approximate.
- [Asinelli](https://www.openstreetmap.org/way/46965352) and [Garisenda](https://www.openstreetmap.org/way/46965353) · The separate shafts follow the orientation and heights of the mapped buildings. [Bologna Welcome](https://www.bolognawelcome.com/en/places/towers-historic-buildings/the-two-towers-garisenda-and-degli-asinelli-eng) describes the two towers. The taper, brickwork, window positions and lean are inferred. The upper part of Garisenda extends beyond its footprint.
- [Arena di Verona](https://www.openstreetmap.org/relation/311873) · The two mapped rings locate the elliptical seating bowl and central opening. The rows, arch profiles and surviving section of the outer wall are approximations. The model omits temporary stage equipment.

## Motorways and rest areas

[Geofabrik’s Italy extract of 29 December 2026](https://download.geofabrik.de/europe/italy/italy-261229.osm.pbf) supplies the road geometry, tags, site records and building outlines. © OpenStreetMap contributors, [ODbL 1.0](https://www.openstreetmap.org/copyright). The three GeoJSON layers are derived databases under ODbL. The checksum is in [motorways.toml](motorways.toml). Complete ways can extend over the border.

- Roads include all ways tagged `motorway`, `trunk`, `motorway_link` or `trunk_link` in that extract. Attributes retain OSM spelling, including shared route numbers. The region follows the lines between nodes, including bridges and tunnels.
- Stops include `highway=services` and `rest_area` objects with centres within roughly 180 m of a mainline, plus nearby Autogrill food outlets within roughly 150 m. Site relations without outlines use the convex hull of their members. Some mapped objects describe the same location. Distances use a national approximation of 82 km per degree east and 111 km per degree north. Proximity can include a local road stop or miss a distant one. It does not establish access or travel direction.
- The Autogrill flag uses mapped names, brands and operators on sites, food outlets and buildings. Amenities come from selected OSM objects within areas or near point stops. An absent tag or empty list gives no assurance about available services.

### Site plans and buildings

[Layouts](layouts.geojson.gz) retains nearby OSM ways for road and pedestrian circulation, buildings, parking, fuel and charging areas. Each way lists records whose buffered geometry intersects it. The buffer is 0.0016° around point stops and 0.00084° around area outlines. Whole ways can extend beyond the site. The local extract omits incomplete ways, invalid geometry and multipolygon assemblies. It can include neighbouring homes and through roads. Proximity gives no information about access or ownership. No extra detail was found for 36 records.

[Photographic references by building](MOTORWAYS.md) identify the visible details used to interpret mapped geometry. Each model is placed near its OSM footprint centroid, in metres with the orientation built into the mesh. The catalogue records the model as inferred. Roofs, porticos and signs can overhang mapped walls. The restaurant models omit interiors and the rest of the service area. The flags and building tags reflect OSM attribution, which can differ from the businesses shown in the photographs. Dorno, for example, has both Eataly and Autogrill signs.

For roof and site comparisons we also consulted [Emilia-Romagna aerial photography, 2023–24](https://servizigis.regione.emilia-romagna.it/wms/rer2023_24_rgb?service=WMS&version=1.3.0&request=GetCapabilities) for Arda, Cantagallo and parts of the A14, [Toscana Geoscopio](https://www502.regione.toscana.it/geoscopio/servizi/wms/OFC_RT.htm) for sections of the A1 and A11, [Regione Lazio, AGEA 2020](https://geoportale.regione.lazio.it/geoserver/ows?service=WMS&version=1.3.0&request=GetCapabilities) for the southern A1 and the Lombardy service below for Brembo, Sebino and Dorno. Older aerial coverage can predate renovations. The [La Macchia Est architect’s photographs](https://www.varrattaarchitect.com/portfolio/autogrill-la-macchia-est/) show the roof and masts. [Publi Route pages 59–60](https://www.pr5.it/pdf/BOOK-fotografico-Publi-Route-2025.pdf#page=59) show the two Chianti entrances.

### A8 · Villoresi, Lainate

The GLBs use metres, with the origin near each mapped building centroid. Roof edges, arch feet and openings were compared with [Ortofoto 2024 © MASAF, AgEA / Regione Lombardia](https://www.cartografia.servizirl.it/arcgis5/services/BaseMap/Ortofoto2024/ImageServer/WMSServer?SERVICE=WMS&REQUEST=GetCapabilities) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Each WMS request covered a 140 m square at 20 cm per pixel in EPSG:7791, centred on the catalogue position. Perspective displacement affects elevated details. Photographs served as visual references. No imagery is embedded.

**[Villoresi Ovest](models/it/motorways/autogrill-restaurant-214108591.glb)** follows [OSM way 214108591](https://www.openstreetmap.org/way/214108591). [Autogrill’s account](https://www.autogrill.com/it/storie/autogrill-1958-la-rinascita-di-villoresi-ovest) gives the historical sign height of 51 m, used here as a guide for the mast. The [post-restoration aerial and exterior views](https://www.artribune.com/progettazione/architettura/2020/12/autogrill-villoresi-ovest-restauro/) show the glazed drum, low wings and branching arch structure. [SVS photographs](https://www.svs-srl.com/1958-autogrill-villoresi-ovest/) show the 1958 lettering and entrance louvres. The [operator’s arch detail](https://www.autogrill.it/locale/villoresi-ovest/) informed the ring, cables and open sign supports. The arch curvature, structural sections and heights after renovation are estimates.

**[Villoresi Est](models/it/motorways/autogrill-restaurant-227760393.glb)** uses [OSM way 227760393](https://www.openstreetmap.org/way/227760393) for placement. The roof extends beyond the mapped wall line into five bays over the forecourt. [Rubner](https://www.rubner.com/it/riferimenti/costruzioni-legno/area-di-servizio-villoresi-est/) describes the laminated timber structure and glazed crown. [MV & Partners](https://retail.mvpartners.it/aree-di-servizio-autogrill/) shows the aluminium cladding and supports during construction. The high edge is about 27.5 m, following [Autogrill’s report, p. 94](https://www.autogrill.com/sites/default/files/atg_sosten_2014_eng.pdf#page=96). The model represents daylight. The [red illumination](https://www.autogrill.it/locale/villoresi-est/) is only visible at night. Skylight pitch, seam spacing and the exact roof profile are inferred.

Both reconstructions approximate the doors, glazing divisions, signs, colours, service equipment and rear elevations. The branding identifies the sites. Trademark rights remain with their owners. The GLBs cover the restaurants only. The fuel stations, parking facilities and interiors are outside these models.

## Firenze · Campanile di Giotto

- [OpenStreetMap way 251650632, v18](https://www.openstreetmap.org/way/251650632/history/18) supplies the footprint, name and 85 m height (© OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright)). The model uses the footprint centroid, with the north axis baked about 1.1° east of true north and the [entrance](https://www.openstreetmap.org/node/4129833605) on the east.
- [Opera di Santa Maria del Fiore](https://duomo.firenze.it/it/scopri/campanile-di-giotto) describes the roughly 15 m square base, 84.7 m crown, three galleries, marble colours and sculpture. The roof cap reaches the mapped 85 m.
- Original inferred geometry by many-town-it (CC0-1.0). [Elevation](https://commons.wikimedia.org/wiki/File:CampanileGiotto-01.jpg) and [corner view](https://commons.wikimedia.org/wiki/File:046_Campanile.jpg) on Wikimedia Commons informed proportions. Piers are regularised. Tracery, sculpture, inlays, bell arrangement and terrace roof are approximate. No imagery embedded.

## Genova · Lanterna di Genova

- [OpenStreetMap relation 19515124](https://www.openstreetmap.org/relation/19515124) supplies the name, 77 m height and [outer ring](https://www.openstreetmap.org/way/245280430). The four corners set the centre and rotation (north wall runs about 12.5° south of east). The [museum](https://www.lanternadigenova.com/) gives 36 m, 33.95 m and 7.05 m for the two stages and lantern, used in preference to OSM part heights. The [40 m rock](https://www.museidigenova.it/it/complesso-monumentale-della-lanterna) and neighbouring fortifications are excluded.
- The original CC0 model approximates the battered foot, shaft widths, openings, corbels, city-facing arms, lantern equipment and colours from Commons views by day ([tower](https://commons.wikimedia.org/wiki/File:Genova_-_La_Lanterna.JPG), [opposite face](https://commons.wikimedia.org/wiki/File:Lanterna_di_Genova_fotografata_da_sud_by_Stephen_Kleckner.jpg)) and [at dusk](https://commons.wikimedia.org/wiki/File:Genova,_A_Lanterna.jpg). No photographs embedded.

## Milano · Arco della Pace

- [OpenStreetMap relation 18237414](https://www.openstreetmap.org/relation/18237414) (© OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright)) supplies the name and joined outer ring. Centre 45.4756924 N, 9.1724253 E. The long edges run about 44.6° north of east. The [Sestiga faces the city](https://tour.milan.it/it/milano/cosa-vedere/dettagli/arco-della-pace-porta-sempione) to the southeast.
- [Lombardia Beni Culturali](https://www.lombardiabeniculturali.it/architetture/schede-complete/LMD80-00431/) gives 24 m wide, 25 m high, Crevola marble over Baveno granite and the bronze groups. [Italian Wikipedia](https://it.wikipedia.org/wiki/Arco_della_Pace) gives a 14.24 m central opening and the inscriptions. The model interprets 25 m as the masonry height, with the staff reaching about 31 m overall. Depth and projecting cornices are estimated from the OSM envelope and façade proportions.
- Original inferred geometry (CC0-1.0). [Front view](https://commons.wikimedia.org/wiki/File:Triumphal_arch_in_Milan_(8870285141).jpg) and [vaults](https://commons.wikimedia.org/wiki/File:Arcopacemilano.jpg) on Wikimedia Commons informed the proportions. Relief scenes, end panels, lettering, capitals, horses and figures are stylised. No imagery embedded.

## Roma · Colosseo

- [OpenStreetMap relation 1834818, v69](https://www.openstreetmap.org/relation/1834818/history/69) (© OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright)). Four outer ways joined unchanged. Fitting the outer and recessed arcs gives a centre of 41.8901986° N, 12.4923196° E and long-axis bearing of 108.8°, baked into the mesh.
- [Dimensions and surviving northern wall](https://en.wikipedia.org/wiki/Colosseum#Physical_description) and [Italian architectural description and restorations](https://it.wikipedia.org/wiki/Colosseo) inform the original CC0 model. The fitted full ellipse is about 189 × 154 m against a published 189 × 156 m. The attic reaches 48.5 m.
- Inferred 80-bay rhythm, brick buttresses, broken wall profiles, seating, finishes and exposed hypogeum. The arena deck is raised to keep the substructures visible on flat ground. No imagery or third-party mesh used.

## Trieste · Faro della Vittoria

- [OpenStreetMap way 36428883, v11](https://www.openstreetmap.org/way/36428883/history/11) (© OpenStreetMap contributors, ODbL) supplies the name, centre and circular outline, about 16.7 m across. The [entrance](https://www.openstreetmap.org/node/424764248) and [approach](https://www.openstreetmap.org/way/851138104) place the door northeast. The projecting memorial faces roughly 221° by inference.
- [ERPAC’s guide](https://farodellavittoria.it/storia-e-guida/) gives 67.85 m overall, including the 7.20 m Victory, and an 8.60 m sailor. Used those dimensions over OSM’s conflicting 57 m tag. [Tecnipe](https://www.tecnipe.it/settori-2/ediliziapubblicaeprivata/edilizia-faro-della-vittoria-di-trieste/) gives the 17.84 m and 44.19 m transitions.
- Original inferred geometry, CC0-1.0. [Commons photograph](https://commons.wikimedia.org/wiki/File:Trieste_-_Faro_della_Vittoria_006.jpg) informed the fluting, galleries, lantern and sculptures. Their profiles, colours, anchor, [inscription](https://it.wikipedia.org/wiki/Faro_della_Vittoria_(Trieste)), openings and rear steps are approximate. No imagery embedded.

## Venezia · Campanile di San Marco

[OpenStreetMap way 252637693](https://www.openstreetmap.org/way/252637693/history/32) (© OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright)) supplies the outline, name and 98.6 m height. The four main corners give a roughly 12.4 × 12.7 m base and a north face pointing 19.5° west of north. Rotation is baked in.

[Architectural description and rebuilding history](https://en.wikipedia.org/wiki/St_Mark%27s_Campanile) corroborate the height, roughly 12 m shaft width and relief directions. Commons views of the [tower](https://commons.wikimedia.org/wiki/File:Campanile_of_St._Mark%27s_Basilica_-_remote_view.jpg), [belfry](https://commons.wikimedia.org/wiki/File:Campanile_of_St._Mark%27s_Basilica_Kozuch_05.JPG), [attic](https://commons.wikimedia.org/wiki/File:Campanile_of_St._Mark%27s_Basilica_Kozuch_03.JPG) and [Gabriel](https://commons.wikimedia.org/wiki/File:Campanile_of_St._Mark%27s_Basilica_-_Details_-_Weathervane_angel.jpg) informed proportions only. Original inferred geometry (many-town-it, CC0-1.0). Tier heights, openings, north portal, bells, sculpture and colours are approximate. The adjoining Loggetta is outside this footprint.

## Venezia · Piazza San Marco and the waterfront

The 26 December 2026 Geofabrik Nord-Est extract supplies the names, footprints and placement (© OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright)). Each model uses the centroid of its own outline with orientation baked into the mesh.

- The domes and portals of [Basilica di San Marco](https://www.openstreetmap.org/way/138800932/history/61) follow the [basilica’s architectural description](https://en.wikipedia.org/wiki/St_Mark%27s_Basilica). The gold panels suggest mosaics.
- [Palazzo Ducale](https://www.openstreetmap.org/way/138803915/history/60) has two tiers of arcades and a [pattern of pink and white stone](https://travelmate.tech/en/italy/venice/doge-s-palace/exterior). The inner courtyard and canal wing are simplified.
- [Biblioteca Nazionale Marciana](https://www.openstreetmap.org/way/206333242/history/32), [Procuratie Nuove](https://www.openstreetmap.org/way/138803888/history/22), [Procuratie Vecchie](https://www.openstreetmap.org/way/410344923/history/16), [Procuratie Nuovissime](https://www.openstreetmap.org/way/410344936/history/13) and [Torre dell'orologio](https://www.openstreetmap.org/way/410344943/history/30) frame the [square and its approach from the lagoon](https://en.wikipedia.org/wiki/Piazza_San_Marco). The rear wings, roof shapes, arcade spacing and clock face are approximate.
- [Colonna di San Marco](https://www.openstreetmap.org/way/430963095/history/26) and [Colonna di San Teodoro](https://www.openstreetmap.org/way/431003750/history/26) use the mapped stepped bases. The winged lion and saint are stylized silhouettes.

Original CC0 geometry. Heights, materials and decorative details are inferred. Some mapped heights describe only part of a structure, such as the first step of a column, so these models make no surveyed height claims.

### Square details

- The [Loggetta del Sansovino](https://www.openstreetmap.org/way/252637694/history/8) and the three flagstaff bases ([south](https://www.openstreetmap.org/way/452881874/history/3), [centre](https://www.openstreetmap.org/way/452881879/history/4), [north](https://www.openstreetmap.org/way/452881884/history/3)) use the same extract. The flagstaff names describe their positions. Pole heights, bronze fittings, flag designs and the Loggetta reliefs are interpretations.
- [Piazza San Marco](https://www.openstreetmap.org/way/446393127/history/13) anchors the pale paving bands on the mapped pedestrian surface. The [square, flagstaffs and Loggetta](https://www.italyscapes.com/places/veneto/venice/see/st-marks-square/) informed the design. The pattern follows the taper of the square. Its spacing, lanterns and café layouts are approximate.
- Gondolas and mooring posts use inferred positions between the mapped piers along the [Molo](https://www.openstreetmap.org/way/175820932). The boats, tables and flags illustrate a possible arrangement on a single day.

### Rialto and the Grand Canal

- The [Rialto Bridge outline](https://www.openstreetmap.org/way/1287188470/history/1) and the [bridge relation](https://www.openstreetmap.org/relation/2289364) identify the crossing. One model replaces the seventeen mapped shop and deck parts listed in the feature. The [City of Venice description](https://tour.venezia.it/it/venezia/cosa-vedere/dettagli/ponte-di-rialto) informed the span and rise of the arch. The model uses local mean sea level as its origin.
- The [Fontego dei Tedeschi](https://www.openstreetmap.org/way/138803475/history/12), [Palazzo dei Camerlenghi](https://www.openstreetmap.org/way/138800761/history/11), [Ca' Ruzzini](https://www.openstreetmap.org/way/138800413/history/10) and [Palazzo Civran](https://www.openstreetmap.org/way/449268089/history/2) follow their mapped outlines in the same December extract.
- These are original CC0 interpretations. Façades, rooflines, carvings, step heights, water clearance and gondola positions are approximate.

### Ponte di Sant’Andrea

The [People Mover](https://www.openstreetmap.org/way/172065179) spans [Ponte di Sant’Andrea](https://www.openstreetmap.org/way/556222869). Pier locations and cantilever lengths are inferred to keep the bridge and its [western](https://www.openstreetmap.org/way/14336228) and [eastern](https://www.openstreetmap.org/way/1064859239) approaches clear.

### Rio dei Tolentini

[San Nicola da Tolentino](https://www.openstreetmap.org/way/138841815/history/17) follows the church outline in the 26 December 2026 north-east Italy extract. OpenStreetMap ways 817545718 and 817545721–730 give the positions and heights of the main volumes, including the [portico](https://www.openstreetmap.org/way/817545722) and [bell tower](https://www.openstreetmap.org/way/817545721). Photographs of the [church entrance](https://commons.wikimedia.org/wiki/File%3AChiesa_di_San_Nicola_da_Tolentino_%28Venice%29.jpg) and [the view along the canal](https://commons.wikimedia.org/wiki/File%3AVenezia_-_Rio_and_Fondamenta_dei_Tolentini_with_view_to_San_Nicola_da_Tolentino.jpg) informed the columns, brickwork and belfry. The trim, windows, roof pitches and colours are approximate. The model is original CC0 geometry and contains no photography.

## Milano · Torre Branca

[OSM relation 18237430](https://www.openstreetmap.org/relation/18237430) names the tower. Its [outer hexagon](https://www.openstreetmap.org/way/28099200) sets the position, orientation and 108 m height. The [upper structure](https://www.openstreetmap.org/way/1329953197) and [mast](https://www.openstreetmap.org/way/1329953196) extend to 114 m. The tapered tubular frame, lift, spiral stair and decks at 97 and 100 m follow [Lombardia Beni Culturali](https://www.lombardiabeniculturali.it/architetture/schede/3m080-00060/). The [museum photograph](https://www.museobranca.it/wp-content/uploads/2014/01/Bra0602-torre.jpg) informed the bracing. The spacing, cabin, railings and aerial are approximate. No photograph is embedded.

## Six-city skyline survey

The remaining skyline additions use the 29 December 2026 [Geofabrik Italy extracts](https://download.geofabrik.de/europe/italy.html) for the north-west, north-east and centre. Each feature records its OpenStreetMap ways or relations in `same`. © OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright). The original meshes are CC0. Footprints and mapped dimensions guide the models. Storeys, façades, structural details, colours, crowns and planting are inferred where the tags give no detail. Repeated elements share construction patterns across buildings.

- In Milan, the Torre Lombardia footprint combines its two mapped wings. Isozaki includes the separately mapped aerial. The central spire group of the Duomo has its own model. Both Bosco Verticale towers are included.
- In Florence, the dome and Torre di Arnolfo have separate models within the cathedral and Palazzo Vecchio. In Rome the St Peter’s model includes the basilica and dome. Eurosky includes both rooftop solar arrays.
- Two unlikely tags are treated as review cases. [B&B Cerila](https://www.openstreetmap.org/way/1223432201) has a 142 m tag on a small residential footprint. Its three storeys are an estimate. In Genoa the [central part tagged 43 levels](https://www.openstreetmap.org/way/1345031664) is modelled with four storeys to match the [west](https://www.openstreetmap.org/way/1345031663) and [east](https://www.openstreetmap.org/way/1345031665) wings. Neither estimate is a surveyed height.

## Milano · Torre al Parco

[OpenStreetMap way 45425086](https://www.openstreetmap.org/way/45425086) supplies the L-shaped footprint, name and 60 m height. The [Lombardia Beni Culturali record and photographs](https://www.lombardiabeniculturali.it/architetture900/schede/p4010-00192/) informed the grey render, red shades, corner terraces, glazed verandas and rooftop terrace. This is an original CC0 interpretation. The balcony enclosures, shade positions, roof equipment and floor spacing are approximate. No imagery is embedded.

## Landmark and bridge survey

The [29 December 2026 Geofabrik extracts](https://download.geofabrik.de/europe/italy.html) for Centro, Nord-Ovest and Nord-Est supply names, coordinates, outlines, bridge paths, building parts and available heights. Each entry in [the catalogue](features.jsonl) identifies its source nodes, ways or relations in `same`. © OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright). The original meshes are inferred architectural models released under CC0. They contain no photographs or third-party meshes.

### Firenze

- [Ponte Vecchio](https://www.openstreetmap.org/relation/5342094) uses the three arch spans of 26.25, 28.85 and 26.35 m and the 18.6 m deck width given by [Art Bonus](https://artbonus.gov.it/174-ponte-vecchio-firenze.html). The overhanging shops, shutters, central opening and [Vasari Corridor](https://www.visittuscany.com/it/attrazioni/il-corridoio-vasariano/) are simplified. The pedestrian path remains open.
- The Arno crossings include the three flattened arches of [Ponte Santa Trinita](https://brunelleschi.imss.fi.it/itineraries/place/PonteSantaTrinita.html) and the five spans of [Ponte alle Grazie](https://tour.firenze.it/it/firenze/cosa-vedere/dettagli/ponte-alle-grazie). The decks of these bridges and Ponte San Niccolò follow approximate road profiles sampled from local map builds.
- The [cathedral](https://duomo.firenze.it/en/discover/cathedral/) surrounds the existing dome with the nave and apses. [Palazzo Vecchio](https://www.openstreetmap.org/relation/1461712) leaves room for the separate [Torre di Arnolfo](https://musefirenze.it/blog/torrediarnolfo/). The Uffizi arcades, Pitti courtyards, marble patterns, openings and roof heights are interpretations.
- The [station outline](https://www.openstreetmap.org/relation/3324492) records one storey above ground as well as underground space. The model depicts the surface hall and separately mapped platform roofs.

### Other cities and modelling limits

- In Genova, the design of [Ponte San Giorgio](https://www.webuildgroup.com/it/il-progetto/) informed the elliptical piers, deck edges and lighting. The eastern supports and approach follow local road clearances. [Way 285464952](https://www.openstreetmap.org/way/285464952) is a small house tagged with 23 levels. The model estimates three storeys and makes no measured height claim.
- In Milano, the cathedral roof and pinnacles follow the layout of the [Duomo terraces](https://www.duomomilano.it/cultura-e-arte/le-terrazze/). Milano Centrale combines the mapped platform roof and its vaulted parts. In Roma, several Tiber bridge profiles follow the locally built roads. Pier spacing, aqueduct arches and city walls are inferred. The [hospital driveway](https://www.openstreetmap.org/way/1547639231) sets the direction of the covered passage at Santo Spirito. Trieste’s castles and Venezia’s canal bridges use mapped footprints with approximate elevations.
- Neighbouring sections of long structures share an OSM ID. A suffix such as `-tratto-2` identifies the next mesh. Terrain and road surfaces are generated separately. Most road and railway decks are freestanding so traffic ways remain intact. Deck widths, grades, clearances and junctions can differ from the roads or terrain, especially on slopes. Canal bridges use a local sea-level datum.
- For sites without measured elevations, storey heights, roofs, façade details, structural bays and colours are estimates. Similar structures share construction patterns. A repeated arch or window does not assert an exact count.
- The [Geofabrik index](https://download.geofabrik.de/index-v1.json) places a [transmitter](https://www.openstreetmap.org/node/2463081578) and a [large building](https://www.openstreetmap.org/way/1251931176) in the Slovenian extract. Both lie in tiles extending past the Italian border near Trieste. The package planner assigns them to Slovenia and the Italian survey excludes them.

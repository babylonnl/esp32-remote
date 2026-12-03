# ESP32-C6 Remote — ontwerp en 3D-printdelen

Afstandsbediening rond de Waveshare **ESP32-C6-Touch-LCD-1.47** (bord 44,5 × 24,55 mm, display 172×320, actief 17,63 × 32,83 mm) met voeding uit 2× 18650 parallel (1S2P) via beveiligingsprint, optioneel MAX17048-brandstofmeter.

## Concept (schets 02, verwerkt in de STL's)
- Staande remote, totale hoogte **119 mm**.
- **Kop**: geschuind vlak 45°, ESP-bord portrait erin verzonken; het scherm van het bord **is** het scherm (±1,4 mm verzonken, geen ruit).
- **USB-C**: wedge-vormige uitsparing onderin de kop, 17 mm breed; de plug wijst schuin omlaag de pocket uit en de kabel verlaat de kop onderaan het 45°-vlak.
- **Voet**: 2× 18650 (Ø18 × 65,3) naast elkaar, as verticaal, op veertjes bovenop het schuifdeksel; deksel schuift in een gesloten geleiderkanaal onderin.
- **Nek/halsvak**: BMS-print + MAX17048 boven de cellen; draden van het 22-pins header vallen door de vloer-opening in de pocket naar beneden.
- **Achterpaneel**: 2 mm plaat in een verzonken sleuf in de achterhelling, 4× M2.5 zelftappend.
- Antennezone: bovenrand van het bord vrij, geen metaal in de kop.
- Materiaal: PETG of ASA.

## STL-printdelen (`stl/`)
| Bestand | Inhoud |
|---|---|
| `behuizing.stl` | Kop + voet in één deel: ESP-pocket, USB-wedge, achterholte, batterijruimte, schuifgeleiders, 4× M2.5 gaten |
| `achterpaneel_kop.stl` | Afdekplaat van de achterholte, 2 mm, 4× doorvoer Ø3,2 |
| `schuifdeksel_voet.stl` | Schuifplaat onderin de voet (batterijdeksel) |
| `generate_stls.py` | Parametrische generator (trimesh + manifold); alle maten aanpasbaar en opnieuw te genereren |
| `preview/*.png` | Renders: iso, frontaal 45°-vlak, zijaanzicht, achterkant, doorsneden, montage |

### Printinstellingen (advies)
- Materiaal **PETG** (of ASA voor buiten/gevoel), nozzle 0,4, laag 0,2 mm, wanden 3, infill 15–20 % gyroid.
- **Oriëntatie behuizing**: voet op het bed, kop omhoog — het 45°-vlak en de pocket printen zonder supports; alleen bruggen intern (plafond batterijruimte ±10 mm span) printen die zonder support.
- Geen supports nodig; gebruik wel een brim als de voet klein op het bed staat.
- Achterpaneel en schuifdeksel plat op het bed.

### Montage
1. ESP-bord portrait in de pocket schuiven (USB naar beneden), scherm van het bord vooraan; de onderrand valt tegen de lip, de bovenrand achter de rand van de pocket.
2. Header-draden door de vloer-opening naar het halsvak; BMS + MAX17048 boven de cellen.
3. 2× 18650 (parallel) op de veertjes op het schuifdeksel; deksel in de gleuf schuiven.
4. Achterpaneel met 4× M2.5×8 zelftappend vastschroeven (bereikbaar door de sleuf in de achterhelling).

### Aannames om bij de v1-print te controleren
- 22-pins header zit aan de **achterkant** van het bord met ±4 mm pennen; de draadopening in de vloer ligt aan de header-zijde (y −13…+6). Zit het header aan de andere kant, dan deze opening in `generate_stls.py` spiegelen.
- Headerpennen rusten op de overgebleven rail (y 6…13,5) die het board op diepte houdt; controleer dit met het echte bord.
- USB-C plug/overmold: de wedge is op ±17 mm breedte gedimensioneerd; controleer tegen de echte plug en verbreed `generate_stls.py` indien nodig.

## Bestanden
| Bestand | Inhoud |
|---|---|
| `stl/` | STL-delen, generator en previews (zie hierboven) |
| `sketches/schets02_zijaanzicht_esp_in_uitsparing.svg` | Zijaanzicht, vooraanzicht, doorsnede voet (schaal 4 px = 1 mm) |
| `sketches/schets03_kop_voet_detail.svg` | Doorsnede kop, aanzicht 45°-vlak, langsdoorsnede voet, nek-detail |
| `sketches/preview/*.png` | PNG-preview van beide schetsen |

## Volgende stap
Eerste testprint van `behuizing.stl`; op basis daarvan passing/toleranties finetunen (pocket ±13,5 mm breed, dekselgleuf, achterpaneel) en evt. 3MF met meerdere delen aanleveren.

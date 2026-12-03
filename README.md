# ESP32-C6 Remote — ontwerpschetsen

Afstandsbediening rond de Waveshare **ESP32-C6-Touch-LCD-1.47** (bord 44,5 × 24,55 mm, display 172×320, actief 17,63 × 32,83 mm) met voeding uit 2× 18650 parallel (1S2P) via beveiligingsprint, optioneel MAX17048-brandstofmeter.

## Concept (schets 02)
- Staande remote, totale hoogte ±117 mm.
- **Kop**: geschuind vlak ±45°, ESP-bord portrait verzonken in een uitsparing (pocket 46,5 × 26,5 × 12), scherm van het bord = scherm van de remote (±1 mm verzonken, geen ruit).
- **USB-C**: wedge-vormige uitsparing in de onderrand van de kop, alleen zo breed als nodig (±17 mm), kabel loopt schuin omhoog de pocket in.
- **Voet**: 2× 18650 (Ø18 × 65,3) naast elkaar, as verticaal, holte 38 × 21 × 70, schuifdeksel vanaf de onderkant.
- **Nek**: draadkanaal Ø8, BMS-print + optionele MAX17048 boven de cellen.
- Antennezone: bovenrand van het bord vrij/dunne lip, geen metaal.
- Materiaaladvies: PETG of ASA.

## Bestanden
| Bestand | Inhoud |
|---|---|
| `sketches/schets02_zijaanzicht_esp_in_uitsparing.svg` | Zijaanzicht, vooraanzicht, doorsnede voet (schaal 4 px = 1 mm) |
| `sketches/schets03_kop_voet_detail.svg` | Doorsnede kop, aanzicht 45°-vlak, langsdoorsnede voet, nek-detail |
| `sketches/preview/*.png` | PNG-preview van beide schetsen |

## Volgende stap
Schets 04: uitgesplitste printdelen (voorhelft kop, achterpaneel kop, voet, schuifdeksel) met maatvoering — de voorbereiding op de 3D-printdocumentset (STL/3MF + printinstructies).

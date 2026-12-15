# MCT-Inventar

Bauteile für Mikrocontrollertechnik und Messtechnik. Datenbasis: `inventory.json`.

## Stand 15.12.2026

Nachprüfung der rekonstruierten Erstfassung anhand des Chat-PDFs und vorhandener Originalfotos: 111 Zeilen, 630 Stück (nach erneuter Zählung in 001.01); separat 1 Kondensatorsortiment mit 24 Werten und nominal 600 Stück. Die ursprüngliche Zählung (101 Zeilen, 627 Stück) war nicht vollständig: zwei beschriebene Renesas-Pmods in 001.09 noch nicht eingerechnet waren; die Lageradresse wurde inzwischen bestätigt. Varianten werden teilweise getrennt geführt. Siehe `AUDIT-2026-12-15.md`. Keine vollständige physische Bestandsprüfung; weitere Kabel, LEDs und der Schulbestand fehlen. Unbekannt bedeutet nicht null Stück. Quellen und offene technische Angaben stehen am jeweiligen Eintrag.

## Datenmodell

- `items`: einzelne Bestandspositionen mit stabiler ID, Kategorie, Stückzahl, Lagerort, optionaler Hersteller-/Typangabe und flexiblen technischen Eigenschaften.
- `assortments`: unverändert sortierte Kits mit Sollmengen je Wert, getrennt von einzeln gezählten Teilen.
- `sites`: `privat` und `schule` mit Erfassungsstatus.
- Lagerorte: Kiste und Box getrennt als Integer; in der Anzeige etwa `003.17`. Für lose Bauteile beide `null`, mit Beschreibung. Die Nummer der Kondensatorkiste ist noch nicht bestätigt.
- `record_status` unterscheidet rekonstruierte, direkt im verfügbaren Gespräch dokumentierte und später überprüfte Einträge. `functional_test` ist unabhängig davon.
- IDs nach Erstellung beibehalten, auch bei Umlagerung. Keine ID aus dem aktuellen Lagerort neu berechnen. Neue IDs müssen eindeutig sein.
- `quantity` ist die berichtete Stückzahl, keine Garantie über Funktion oder tatsächlichen aktuellen Bestand. Sortiment-Sollmengen werden nicht mit den Einzelbeständen addiert, außer bei ausdrücklich als nominal gekennzeichneten Summen.
- Technische Angaben mit SI-Einheiten im Schlüsselnamen (z. B. `capacitance_F`, `supply_V`). Nicht bekannte Werte weglassen; vermutete Eigenschaften ausdrücklich markieren.

## Validieren und lokal ansehen

```sh
python -m pip install jsonschema
python tools/validate.py
python -m http.server 8000
```

Dann `http://localhost:8000` aufrufen. Alternativ `index.html` direkt öffnen und über „JSON öffnen“ die lokale `inventory.json` auswählen. Die Oberfläche verändert keine Daten; sie liest die JSON-Datei. Keine externen Bibliotheken oder Netzwerkanfragen außer dem lokalen Laden der JSON-Datei.

## Bestandsänderungen

JSON ändern, validieren und committen. Bei Daten aus Gesprächen Unsicherheiten nicht als bestätigte technische Werte ausgeben. Git speichert die Historie. Kein öffentlicher Zugriff erforderlich; das Repository soll privat sein.

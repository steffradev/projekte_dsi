## Module importieren

import random
import csv

## Busse erstellen
bus_id = ["B1", "B2", "B3", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10"]

## Anzahl von Fahrten und Fahrgästen pro Bus für 365 Tage simulieren

bus_gesamt = []

for b in bus_id:

    for i in range(365):
        anzahl_guest = random.randint(15, 420)
        anzahl_fahrten = random.randint(3, 6)

        # Dictionary erstellen
        tag = {
            "Bus-ID": b,
            "Tag": i+1,
            "Anzahl Personen": anzahl_guest,
            "Anzahl Fahrten": anzahl_fahrten
        }

        bus_gesamt.append(tag)

### csv Datei erstellen
spalten = list(bus_gesamt[0].keys())
spalten

dateiname = "bus.csv"
with open(dateiname, mode="w", newline="", encoding="utf-8") as datei:
    writer = csv.DictWriter(datei, fieldnames=spalten)
    writer.writeheader()
    writer.writerows(bus_gesamt)
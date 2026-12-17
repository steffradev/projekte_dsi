# Module importieren

import random
import csv
from datetime import date, timedelta

# Dict anlegen für Tickets mit Preisen
ticket_products = {"Einzelfahrt Kind" : 1.50, "Einzelfahrt Erwachsener" : 2.00, "Einzelfahrt Ermäßigt" : 1.80, "Monatskarte Kind" : 36, "Monatskarte Erwachsener": 48, "Monatskarte Ermäßigt" : 43.20, "Jahreskarte Kind" : 432, "Jahreskarte Erwachsener" : 528, "Jahreskarte Ermäßigt" : 475.20}

# Zeitraum festlegen für zufälliges Datum
date_start = date(2025, 1, 1)
date_end = date(2025, 12, 31)
days_in_range = (date_end - date_start).days            # sollte 365 Tagen entsprechen

# List erstellen für Sammlung der Daten
ticket_data = []

# Datensatz mit zufälligen Tickets und zufälligem Datum generieren

for i in range(400000):
    random_ticket = random.choice(list(ticket_products.keys()))      # Zufällige Auswahl eines Produkts
    ticket_price = ticket_products[random_ticket]       # Zuweisung des Preises zum Produkt
    bus_line = random.randint(1, 3)
    # Zufälliges Datum wählen im definierten Zeitraum
    purchase_date = date_start + timedelta(
        days=random.randint(0, days_in_range))

    #print(f"{purchase_date};{random_ticket};{ticket_price}")      # Test für Ausgabe

    # Eintrag für csv erstellen
    ticket_sales = {
        "Date" : purchase_date,
        "Bus Line" : bus_line,
        "Product" : random_ticket,
        "Price" : ticket_price
    }
    # Eintrag der Liste für Export hinzufügen
    ticket_data.append(ticket_sales)

#print(ticket_data)         # Test für Ausgabe

# Erster Listeneintrag = Spaltenbezeichnung für csv
spalten = list(ticket_data[0].keys())
#spalten


dateiname = "ticket_verkaeufe.csv"

# Datei erzeugen und Daten übergeben
with open(dateiname, mode="w", newline="", encoding="utf-8") as datei:
    writer = csv.DictWriter(datei, fieldnames=spalten)
    writer.writeheader()
    writer.writerows(ticket_data)
jmena = [
    "Adam", "Eva", "Michal", "Petra", "Lukáš", 
    "Klára", "Jan", "Tereza", "Karel", "Monika", 
    "Filip", "Zuzana", "David", "Martina", "Jakub", 
    "Veronika", "Roman", "Alice", "Tomáš", "Kristýna"
]


# zápisky: Výpis třetího jména v seznamu (indexování začíná od 0)
print(jmena[2])
# zápisky: Výpis jmen od druhého do čtvrtého (index 1 až 3)
print(jmena[1:4])
# zápisky: Výpis prvních jedenácti jmen
print(jmena[:11])
# zápisky: Výpis jmen od patnáctého do konce
print(jmena[14:])

# zápisky: Přidání nového jména na konec seznamu pomocí append
jmena.append("Radek")
print(jmena)

# zápisky: Přepsání třetího jména v seznamu
jmena[2] = "Emil"
print(jmena)

# zápisky: Vložení nového jména na začátek seznamu pomocí insert
jmena.insert(0, "Max")
print(jmena)

# zápisky: Odebrání jména na základě indexu pomocí pop a uložení do proměnné
odebrana_hodnota = jmena.pop(5)
print(jmena)
print(f"Odebral jsem {odebrana_hodnota}")

# zápisky: Odebrání jména na základě hodnoty pomocí remove
jmena.remove("David")



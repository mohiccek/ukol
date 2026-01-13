import random
animals = [
    "pes", "kočka", "kůn", "ryba", "lev"
]
slovesa = [
    "má", "myje", "žere", "ničí", "hraje"
]
veci = [
    "míč", "telefon", "nůž", "obal", "tužku"
]
aktivity = [
    "hrál", "rybařil", "závodil", "vařil", "objednával"
]
for x in range(3):  
    a = random.randint(0, 4)
    b = random.randint(0, 4)
    c = random.randint(0, 4)
    d = random.randint(0, 4)


    print(f"Přišel jsem pozdě, protože {animals[a]} {slovesa[b]} můj/mojí {veci[c]} zatímco jsem {aktivity[d]}")

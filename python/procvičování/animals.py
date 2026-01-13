
# zápisky: Funkce animals vypíše několikrát "ovce" a jednou "pes"
def animals(n):
    # zápisky: Cyklus, který vypíše "ovce" n-krát
    for ovce in range(n):
        print("ovce")
    # zápisky: Po cyklu vypíše "pes"
    print("pes")

# zápisky: Zavolání funkce animals s argumentem 10
animals(10)     


import random

def animals(n):

    # zápisky: Pokud je n větší než 10, vygeneruje se náhodná pozice pro růžovou ovci
    if n > 10:
        růžová_ovce = random.randint(1, n)
    else:
        růžová_ovce = -1  # zápisky: Pokud n není větší než 10, růžová ovce nebude

    # zápisky: Prochází všechny ovce a na náhodné pozici vypíše "růžová ovce"
    for cislo_ovce in range(n):
        if cislo_ovce == růžová_ovce:
            print("růžová ovce")
        print("ovce")
    # zápisky: Po cyklu vypíše "pes"
    print("pes")


# zápisky: Zavolání funkce animals s argumentem 15
animals(15)
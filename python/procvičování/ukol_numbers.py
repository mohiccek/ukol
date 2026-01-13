# zápisky: Funkce small_numbers spočítá, kolik čísel v seznamu je menších než k
def small_numbers(numbers, k):
    vysledek = 0  # zápisky: Počítadlo čísel menších než k
    for x in numbers:
        # zápisky: Pokud je číslo menší než k, zvýší se počítadlo
        if x < k:
            vysledek = vysledek + 1
    print(vysledek)  # zápisky: Výpis výsledku

# zápisky: Zavolání funkce small_numbers s konkrétním seznamem a hodnotou k
print(small_numbers([6, 8, 10, 1, 24, 38], 7))
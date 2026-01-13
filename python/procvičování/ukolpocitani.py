
# # zápisky: Funkce pocitani vypíše čísla od 1 do n-1, kromě čísla 13
# def pocitani(n):
#     for numbers in range(1, n):
#         # zápisky: Pokud je číslo 13, přeskočí se
#         if numbers == 13:
#             continue
#         else:
#             print(numbers)

# # zápisky: Zavolání funkce pocitani s argumentem 22
# print(pocitani(22))


# # zápisky: Funkce zigzag vypíše čísla od 1 do n-1, sudá čísla s odsazením
# # def zigzag(n):
#     for f in range(1, n):
#         # zápisky: Pokud je číslo sudé, vypíše se s odsazením
#         if f % 2 == 0:
#             print("  ", f)
#         else:
#             # zápisky: Pokud je číslo liché, vypíše se bez odsazení
#             print(f)

# # zápisky: Zavolání funkce zigzag s argumentem 25
# # zigzag(25)

def zigzag(n):
    for i in range(n):
        if i % 5 :
            print(i)
        else : 
            print("BOOM")

zigzag(30)    
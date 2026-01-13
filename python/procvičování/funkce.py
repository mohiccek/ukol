# def ukazka(jmeno1, jmeno2):
#  print("Ahoj!" ,jmeno1)
#  print("hi", jmeno2)
#  print("Hallo",)
#  print("Ciao" ,)

#  ukazka("kvído", "Anděla")
#  ukazka("Emil", "Fridolina")

zadane_km = int(input("Kolik km chceš převést na míle: "))

def convertor(km):
    mile=km * 0.62
    return mile

vysledek = convertor(zadane_km)

print(zadane_km, "km je", vysledek, "míl")
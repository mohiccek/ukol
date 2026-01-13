print("Dobry den géčko")

jmeno = "Jarmil"
cislo = 5
bool = True
des_cislo = 5.5   


print(jmeno)

seznam_studentu = ["hugo","radek","peci","Jarmil"]

# if cislo == 5:
#     print(bool)
# elif cislo >5:
#     print("cislo je vetsi nez 5")
# else:print()


print(seznam_studentu)

for student in seznam_studentu:
    print (student)
for x in range (1,  6):
    print(x)

for y in range (11):        # nejpouzivatelnejsi
    print(y)
    #range ["od kolika, do kolika, po kolika"]
    for z in range (20, 5, -1):
        print(z)

for n in range (4, 17, 2):
    print(n)



    pocitadlo = 1
    while pocitadlo < 11:
        print(pocitadlo)
        pocitadlo += 1 # pocitadlo = pocitadlo + 1;

def pozdrav ():
    print("dobry den")
    

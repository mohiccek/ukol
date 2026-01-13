pincode = 1234
pocitadlo = 1
while pocitadlo <= 4:
    pocitadlo = pocitadlo + 1
    odhad = int(input("Napiš kod"))
    if odhad == pincode:
        print("správný kod")
        break
    else:
        print("Spatne zkuste znovu")
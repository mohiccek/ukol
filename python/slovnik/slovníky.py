#dictionary(slovník) soubor zpárovaných klíčů a hodnot (key - value)
#levá strana = key, pravá strana = value

telefonni_seznam = {
    "Emil": "111 222 333",
    "Marek": "222 333 444",
    "Petr": "333 444 555",

}

print(telefonni_seznam["Petr"])

cat = {
    "jméno": "Garfield",
    "věk": 15,
    "barva": "oranžová",
    "žije": True,
    "oblíbené_jídlo": "lasagne",
    "kamarádi": ["pes", "myš", "kuchař"],
}
print(cat)
print(cat["barva"])
print(cat["kamarádi"][2])

for klic in cat:
    print(klic)

for klic, hodnota in cat.items():
    print(f"klic {klic}, hodnota{hodnota}")

#vypiš všechny hodnoty
for klic in cat.values():
    print(hodnota)

for kamarad in cat["kamarádi"]:
    print(kamarad)

cat["klubko"]= "6m"

print(cat)

cat["věk"] = 16

if "oblíbené_jídlo" in cat:
    print("Ano")

print(cat["věk"])
    
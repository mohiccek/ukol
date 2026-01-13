uziv_input = input("Stiskni klavesu...")

# if uziv_input.lower() == "a":
#     print("Uzivatel napsal a")
# elif uziv_input.lower() == "b":
#     print("Uzivatel napsal b")
# elif uziv_input.lower() == "c":
#     print("Uzivatel napsal c")


match uziv_input.lower():
    case "a":
        print("Uzivatel napsal a")
    case "b":
        print("Uzivatel napsal b")
    case "c":
        print("Uzivatel napsal c")
    case "d":
        print("Uzivatel napsal d")
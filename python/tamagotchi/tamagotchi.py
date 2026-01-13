import sys
import datetime as dt
import json
import os
kocka = {}


default_kocka = {
    "jméno": "Alie",
    "hlad": 50,
    "žízen": 0,
    "barva": "fialová",
    "životy": 100,
    "čistota": 100,    
    "energie": 90,
    "žije": True,
    "věk": 0,
    "něštastnost": False,
    "nemoc": False,
}

puvodni_cas = dt.datetime.now()
def main():
    load()

    print("Vítejte ve hře")
    print("""
          ⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣴⣶⣿⣿⣿⣿⣶⣶⣦⣄⣠⣤⣤⣄⣀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢀⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡙⢿⣿⣦⡀⠀⠀
⠀⣠⢖⡵⢀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄⢻⣿⣿⣆⠀
⢸⣏⣾⠃⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⣿⣿⣿⡇
⣼⣿⣿⢠⣿⣿⣿⣿⡿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⣿⣿⣿⣿
⢿⣿⣿⣾⣿⣿⡿⣿⡇⣿⣧⢻⣿⣿⣿⣿⣿⣿⣿⣿⡟⢻⣿⣿⣿⣷⣿⣿⣿⡟
⠘⢿⣿⣿⣿⣿⣿⡈⠳⠘⢿⣧⠹⡷⢻⣿⡿⣿⣿⡟⠁⢸⣿⣿⣿⣿⣿⣿⡿⠁
⠀⠈⣿⣿⠟⢹⠀⢀⣈⣉⡛⠳⠄⠁⢸⠏⠠⠟⢛⣉⣁⠀⠀⡏⡙⣿⣿⠏⠀⠀
⠀⠀⠹⣿⠈⠻⡗⢻⢹⣿⣿⠳⠀⠀⠀⠀⠀⠚⣿⣿⡟⡟⠒⡿⠁⣿⠋⠀⠀⠀
⠀⠀⢀⡏⣧⡀⣇⠈⠁⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠈⠀⢸⠀⣴⣧⠀⠀⠀⠀
⠀⠀⢸⢻⣿⣷⣾⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⣾⣿⢿⠀⠀⠀⠀
⠀⠀⢸⢸⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⢸⡆⠀⠀⠀
⠀⠀⢸⢸⣿⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⢻⣿⢸⡇⠀⠀⠀
⠀⠀⢸⢸⣿⢹⣿⣿⣿⣿⡗⠦⣀⠀⠀⠀⣀⡤⢺⣿⣿⣿⣿⢸⡿⢸⠁⠀⠀⠀
⠀⠀⠘⠈⣿⡞⣿⣿⣿⣿⡇⠀⠀⠉⠒⠋⠁⠀⢸⣿⣿⣿⡇⣿⡇⡞⠀⠀⠀⠀
⠀⠀⠀⠀⢹⣷⢹⣿⠿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠛⠿⡟⣼⡿⠀⠁⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠁⠀⠀⠀⠀⠀⠀
          """)
    while True:
        print("Vítej")
        print(f"Pro ukončení {kocka["jméno"]} napiš konec. \n ")
        print(f"Pro krmeni {kocka["jméno"]} stiskni k. \n ")
        print(f"Pro hraní s {kocka["jméno"]} stiskni h. \n ")
        print(f"Pro spánek {kocka["jméno"]} stiskni s. \n ")
        print(f"Pro zobrazeni statu {kocka["jméno"]} napis stats. \n ")
        print(f"Pro resetovaní {kocka["jméno"]} napiš reset. \n ")
        
        uziv_input = input()
        if uziv_input.lower == "konec":
            print("Ukončení programu... bye")
            break
        
        

        

        match uziv_input.lower():
            case "k":
                krmeni()
            case "h":
                hrani()
            case "s":
                spanek()
            case "stats":
                vypis_status()
            case"reset":
                reset_game()
            
            


        zkontroluj_status()
        hladoveni()
        save()
        

def krmeni():
    kocka["hlad"] -= 10
    print(f"{kocka["jméno"]} vypadá šťastně.\nHlad je {kocka["hlad"]}.")




def zkontroluj_status():
    if kocka["životy"] <= 0:
        kocka["žije"] = False
        print(f"{kocka["jméno"]} umřel.")
        exit()

    if kocka["hlad"] > 120 or kocka["hlad"] < -20:
        kocka["životy"] -= 10

def hrani():
    kocka["energie"] -= 10
    kocka["hlad"] += 10
    kocka["žízen"] += 10
    kocka["něštastnost"] = False
    print(f"{kocka["jméno"]} si hrala.\nEnergie je {kocka["energie"]}.")
    print(f"{kocka["jméno"]} .\nHlad je {kocka["hlad"]}.")
    print(f"{kocka["jméno"]} .\nŽízen je {kocka["žízen"]}.")

def spanek():
    kocka["energie"] = 100
    print(f"{kocka["jméno"]} se vyspala.\nEnergie je {kocka["energie"]}.")

def vypis_status():
    print(f"""
            Hlad je {kocka["hlad"]}
            Žízen je {kocka["žízen"]}
            Energie je {kocka["energie"]}
            Zdravý je {kocka["životy"]}
            Jmenuje se {kocka["jméno"]}
          """)
def hladoveni():
    global puvodni_cas
    
    ted = dt.datetime.now()

    if ted > puvodni_cas + dt.timedelta(seconds=10):
        kocka["hlad"] += 10
        print(f"{kocka["jméno"]} zacina mit hlad...")
        puvodni_cas = ted
def starnuti():
    global puvodni_cas

    ted = dt.datetime.now()
def save():
    global kocka
    with open("save_data.json", "w", encoding="utf-8") as f:
        json.dump(kocka, f, ensure_ascii=False, indent=4)

def reset_game():
    global kocka, default_kocka
    kocka = default_kocka 
    save()



def load():
    #TODO reset hry, kontrola existence save_game.json
    global kocka, default_kocka

    if os.path.exists("save_data.json"):
        with open("save_data.json", "r", encoding="utf-8") as f:
            kocka = json.load(f)

    else:
        kocka = default_kocka
        save()

    

if __name__ == "__main__":
    main()
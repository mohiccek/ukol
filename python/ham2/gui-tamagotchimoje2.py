import sys
import datetime as dt
import json
import os
from nicegui import ui
from PIL import Image
kocka = {}


zprava = None
spritesheet = Image.open("cat.png")
obrazek = None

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

def piti():
    kocka["žízen"] = 0

    zprava.text = (f"{kocka['jméno']} to je prošlý ne?🫗🥛.")
    ui.notify("Žízen je 0.🫗")
    obrazek.source = "napitvody.png"



def leceni():
    kocka["životy"] = min(100, kocka["životy"] + 20)
    kocka["energie"] -= 10

    zprava.text = (f"{kocka['jméno']} auuuuu🏥. Životy je {kocka['životy']}%. Energie je {kocka['energie']}%.")
    ui.notify("Zdravý +20💊")
    obrazek.source = "doktor.png"

    zkontroluj_status()

def sprcha():
    kocka["čistota"] = 100
    kocka["energie"] -= 10
    

    zprava.text = (f"{kocka['jméno']} mnaaaaaaauuuuu🚿. Čistota je {kocka['čistota']}%. Energie je {kocka['energie']}%.")
    ui.notify("Čistota je 100%.🚿") 
    obrazek.source = "kockashower.png"

    zkontroluj_status()


def krmeni():
    kocka["hlad"] -= 10
    print(f"{kocka["jméno"]} HAM HAM mnam.\nHlad je {kocka["hlad"]}.")
    zprava.text = (f"{kocka['jméno']} mnam HAM. Hlad je {kocka['hlad']}🍗.")
    ui.notify(f"Hlad je {kocka['hlad']}.")
    obrazek.source = vystrihni_obrazek(3, 8)
    zkontroluj_status()



def zkontroluj_status():
    if kocka["životy"] <= 0:
        kocka["žije"] = False
        print(f"{kocka["jméno"]} umřel💀.")
        
        exit()

    if kocka["hlad"] > 120 or kocka["hlad"] < -20:
        kocka["životy"] -= 10
        exit()
    starnuti()
    hladoveni()
    save()


def hrani():
    kocka["energie"] -= 10
    kocka["hlad"] += 10
    kocka["žízen"] += 10
    kocka["něštastnost"] = False
    print(f"{kocka["jméno"]} si hrala.\nEnergie je {kocka["energie"]}⚡.")
    print(f"{kocka["jméno"]} .\nHlad je {kocka["hlad"]}.")
    print(f"{kocka["jméno"]} .\nŽízen je {kocka["žízen"]}.")
    zprava.text = (f"{kocka['jméno']} si hrala. Energie je {kocka['energie']}⚡. Hlad je {kocka['hlad']}🍗. Žízen je {kocka['žízen']}.")
    ui.notify(f"Energie je {kocka['energie']}⚡.")
    ui.notify(f"Hlad je {kocka['hlad']}🍗.")
    ui.notify(f"Žízen je {kocka['žízen']}🫗.")
    obrazek.source = vystrihni_obrazek(1, 10)
    zkontroluj_status()

def spanek():
    kocka["energie"] = 100
    print(f"{kocka["jméno"]} se vyspala.\nEnergie je {kocka["energie"]}.")
    zprava.text = (f"{kocka['jméno']} se vyspala. Energie je {kocka['energie']}.")
    ui.notify(f"Energie je {kocka['energie']}.")
    obrazek.source = vystrihni_obrazek(0, 48)
    zkontroluj_status()

def vypis_status():
    print(f"""
            Hlad je {kocka["hlad"]}
            Žízen je {kocka["žízen"]}
            Energie je {kocka["energie"]}
            Zdravý je {kocka["životy"]}
            Jmenuje se {kocka["jméno"]}
            Čistota je {kocka["čistota"]}
            Životy jsou {kocka["životy"]}
            Žízen je {kocka["žízen"]}
          """)
    zprava.text = (f"""
            Hlad je {kocka["hlad"]}
            Žízen je {kocka["žízen"]}
            Energie je {kocka["energie"]}
            Zdravý je {kocka["životy"]}
            Jmenuje se {kocka["jméno"]}
            Čistota je {kocka["čistota"]}
            Životy jsou {kocka["životy"]}
            Žízen je {kocka["žízen"]}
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

    if ted > puvodni_cas + dt.timedelta(hours=10):
        kocka["věk"] += 1
        print(f"{kocka["jméno"]} je o rok starší. Nyní má {kocka["věk"]} let.")
        puvodni_cas = ted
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
def vystrihni_obrazek(x, y):
    x = x * 64
    y = y * 64
    return spritesheet.crop((x, y, x + 64, y + 64))
    

def main():
    global zprava, obrazek
    tlacitka = {
        "Krmit": krmeni,
        "Hrat si": hrani,
        "Spat": spanek,
        "Status": vypis_status,
        "Sprcha": sprcha,
        "Leceni": leceni,
        "Piti": piti,
    }


    load()

    ui.query("body").style("background-color: #FFFAED")

    with ui.element().classes("w-full h-full flex flex-col items-center justify-center gap-5"):
        obrazek = ui.image(vystrihni_obrazek(0, 0)).classes("w-32 h-32")
        zprava = ui.label("Vítejte ve hře Tamagotchi")
        with ui.grid(columns=3):
            for jmeno, funkce in tlacitka.items():
                ui.button(jmeno, on_click=funkce).props('color=purple rounded glossy')
   
    print("Vítejte ve hře")
    
   
        

    zkontroluj_status()
    

    ui.run(native=True)

main()
from nicegui import ui

def hokus():
    ui.notify("Hokus pokus!")
def pokus():
    ui.notify("Pokus pokus!")
def lokus():
    ui.notify("Lokus pokus!")


tlacitka= {
    "První" : hokus,
    "Druhý" : pokus,
    "Třetí" : lokus,
}


with ui.element("div").classes("w-full h screen flex items-center justify-center flex-col gap-5"):

    ui.label("Hello, NiceGUI!").classes("text-blue-400 text-3xl")
    ui.label("Bye, NiceGUI!").classes("color: red")
    ui.button("Click me", on_click=hokus)


    with ui.grid(columns=3):
        for jmeno, funkce in tlacitka.items():
            ui.button(jmeno, on_click=funkce)


ui.run(native=True)
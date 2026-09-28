""" Dieses ist das Hauptmodul für die Nutzun der Kaffee Maschine
"""

# Das Initiale Menü
menu = {
    "Latte" : 5.00,
    "Espresso" : 3.00,
    "Cappuchina" : 4.50
}

def create_menu_screen(initial_menu: dict) -> str:
    """Diese Funktion wird verwendet um aus den Menü 
    einen formatierten String zu erstellen

    Args:
        initial_menu (dict): Das Initiale Menü wo der Preis 
        als Value und der Name als Key vorhanden ist.

    Returns:
        str: das formatierte Menü
    """
    keys = initial_menu.keys()
    output = ""
    for key in keys:
        output += f"{key}: {initial_menu[key]:.2f}€\n"
    return output

if __name__ == "__main__":
    while True:
        #Anzeige von dem Menü
        print(create_menu_screen(menu))

        #Eingabe Aufforderung für den Nutzer
        user_input = input("Bitte wählen Sie Ihr Getränk:\n")
        user_input = user_input.upper()

        #Hier wird die Zuordnung von der Benutzereingabe und den Schlüssel vorgenommen
        match user_input:
            case "LATTE":
                item = "Latte"
            case "ESPRESSO":
                item = "Espresso"
            case "CAPPUCCINO":
                item = "Cappuccino"
            case "OFF": #Sonderfall das Gerät soll ausgeschaltet werden
                print("Das Gerät wird ausgeschaltet!\n")
                break
            case _: #Sonderfall das die Eingabe kann nicht zugeordnet werden.
                print("Die Eingabe konnte nicht gefunden werden!\n")
                continue
        print(f"Bitteschön Ihr {item}! Für {menu[item]:.2f}€!\n")

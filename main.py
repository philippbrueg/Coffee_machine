""" Dieses ist das Hauptmodul für die Nutzun der Kaffee Maschine
"""

# Das Initiale Menü
menu = {
    "Latte" : 5.00,
    "Espresso" : 3.00,
    "Cappuccino" : 4.50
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

def payment(cost: float) -> bool:
    """Diese Funktion wird verwendet um die Bezahlung des Getränkes
    abzuwickeln
    
        Args:
            cost (float): Die Kosten des bestellten Getränkes
    
        Returns:
            bool: Gibt zurück, ob die Bezahlung erfolgreich ausgeführt wurde.
        """
    while cost > 0:
        cur_pay = input(f"Sie müssen {cost:.2f}€ bezahlen: \n Bitte werfen Sie Geld ein! \n Zum Abbrechen geben Sie 0 an! \n")
        try:
            cur_pay = float(cur_pay)
            match cur_pay:
                case 0.10:
                    pass
                case 0.20:
                    pass
                case 0.50:
                    pass
                case 1.00:
                    pass
                case 2.00:
                    pass
                case 0.00:
                    print("Schade! Bis später!")
                    return False
                case _:
                    print("Bitte eine passende Münze einwerfen!")
                    cur_pay = 0

            cost = cost - cur_pay
        except ValueError:
            print("Bitte gib eine Zahl an!")
    if cost != 0:
        print(f"Hier Ihr Rückgeld von {abs(cost):.2f}€")
    return True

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
        if payment(menu[item]):
            print(f"Bitteschön Ihr {item}! Für {menu[item]:.2f}€!\n")

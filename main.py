menu = {
    "Latte" : 5.00,
    "Espresso" : 3.00,
    "Cappuchina" : 4.50
}

def create_menu_screen(menu: dict) -> str:
    keys = menu.keys()
    output = ""
    for key in keys:
        output += f"{key}: {menu[key]:.2f}€\n"
    return output

if __name__ == "__main__":
    while True:
        print(create_menu_screen(menu))
        user_input = input("Bitte wählen Sie Ihr Getränk:\n")
        user_input = user_input.upper()
        match user_input:
            case "LATTE":
                print(f"Bitteschön Ihr Latte! Für {menu["Latte"]:.2f}€!\n")
            case "ESPRESSO":
                print(f"Bitteschön Ihr Espresso! Für {menu["Espresso"]:.2f}€!\n")
            case "CAPPUCCINO":
                print(f"Bitteschön Ihr Cappuccino! Für {menu["Cappuccino"]:.2f}€!\n")
            case "OFF":
                print("Das Gerät wird ausgeschaltet!\n")
                break
  

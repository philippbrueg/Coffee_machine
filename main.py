""" Dieses ist das Hauptmodul für die Nutzun der Kaffee Maschine
"""
import datetime

class Machine:
    def __init__(self):
        self.__water_tank = 2000
        self.__beans = 500
        self.__milk_tank = 1000
        self.__cash = {"0.10": 0,
                       "0.20": 0,
                       "0.50": 0,
                       "1.0": 0,
                       "2.0": 0}

    def get_water_tank(self) -> int:
        return self.__water_tank

    def get_beans(self) -> int:
        return self.__beans

    def get_milk_tank(self) -> int:
        return self.__milk_tank
    
    def get_cash(self) -> dict:
        """Gibt die aktuelle Geldmenge als Summe und die einzelenen Münzen zurück

        Returns:
            dict: Rückgabe als dict mit "Summe" als Key für die Summe
            und die Werte der Münzen für die einzelnen Münzen
        """
        sum = 0
        for coin in self.__cash.keys():
            sum += self.__cash[coin] * float(coin)
        return {
            "Summe": sum,
            **self.__cash
        }

    def set_water (self, amount: int):
        if self.__water_tank + amount <= 2000 and self.__water_tank + amount >= 0:
            self.__water_tank += amount
        else:
            print("Wasser nicht korrekt!")

    def set_beans (self, amount: int):
        if self.__beans + amount <= 500 and self.__beans + amount >= 0:
            self.__beans += amount
        else:
            print("Bohnenmenge nicht korrekt!")

    def set_milk (self, amount: int):
        if self.__milk_tank + amount <= 1000 and self.__milk_tank + amount >= 0:
            self.__milk_tank += amount
        else:
            print("Milch nicht korrekt!")

    def set_cash (self, coin: float, adding: bool):
        if coin in muenzen:
            if adding:
                self.__cash[str(coin)] += 1
            else:
                if self.__cash[str(coin)] - 1 >= 0:
                    self.__cash[str(coin)] -= 1
                else: print("Keine Münzrückgabe möglich.")
        else:
            print("Bitte mögliche Münze einwerfen")





# Das Initiale Menü
coffee_machine = Machine()

menu = {
    "Latte" : {"preis": 5.00, "water": 100, "oat_milk": 250, "coffee": 25},
    "Espresso" : {"preis": 3.00, "water": 50, "oat_milk": 0, "coffee": 20},
    "Cappuccino" : {"preis": 4.50, "water": 250, "oat_milk": 250, "coffee": 25}
}

muenzen = [0.10, 0.20, 0.50, 1.00, 2.00]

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
        output += f"{key}: {initial_menu[key]["preis"]:.2f}€\n"
    return output

def payment() -> bool:
    """Diese Funktion wird verwendet um die Bezahlung des Getränkes
    abzuwickeln
    
        Args:
            item (str): Die Kosten des bestellten Getränkes
    
        Returns:
            bool: Gibt zurück, ob die Bezahlung erfolgreich ausgeführt wurde.
        """
    cost = menu[item]["preis"]
    input_coins = []
    while cost > 0:
        cur_pay = input(f"""Sie müssen {cost:.2f}€ bezahlen: \nBitte werfen Sie Geld ein! \n
Zum Abbrechen geben Sie 0 an! \n""")
        try:
            cur_pay = float(cur_pay)
            if cur_pay == 0.00:
                print("Schade! Bis später!")
                return False
            if cur_pay not in muenzen:
                print("Bitte eine passende Münze einwerfen!")
                continue
            input_coins.append(cur_pay)
            cost = cost - cur_pay
        except ValueError:
            print("Bitte gib eine Zahl an!")
    machine.set_beans(menu[item]["coffee"] * -1)
    machine.set_milk(menu[item]["oat_milk"] * -1)
    machine.set_water(menu[item]["water"] * -1)
    for coin in input_coins:
        machine.set_cash(coin,True)
    if cost != 0:
        print(f"Hier Ihr Rückgeld von {abs(cost):.2f}€")

    for coin in input_coins:
        coffee_machine.set_cash(coin,True)
    coffee_machine.set_beans(menu[item]["coffee"] * -1)
    coffee_machine.set_milk(menu[item]["oat_milk"] * -1)
    coffee_machine.set_water(menu[item]["water"] * -1)
    return True

def check_enough_ressources() -> bool:
    """
    Check if enough ressources are availbale in the coffee machine

    Returns:
        bool: True if there is enough
    """
    if coffee_machine.get_beans() >= menu[item]["coffee"] and coffee_machine.get_milk_tank() >= menu[item]["oat_milk"] and coffee_machine.get_water_tank() >= menu[item]["water"]:
        return True
    return False

def replenish():
    ressource = ""
    try:
        ressource = "milk"
        milk = input(f"Wie viel Milch wollen Sie einfüllen? \n")
        machine.set_milk(int(milk))
        ressource = "beans"
        beans = input(f"Wie viele Gramm Bohnen wollen Sie einfüllen? \n")
        machine.set_beans(int(beans))
        ressource = "water"
        water = input(f"Wie viel Wasser wollen Sie einfüllen? \n")
        machine.set_water(int(water))
        with open(f"Output/ressource_logs/{datetime.datetime.now().strftime("%Y%m%d")}", encoding = "utf-8", mode = "a") as f:
            f.write(f"""Uhrzeit: {datetime.datetime.now().strftime("%H:%M:%S")}
Milch: Um {milk} erhöht auf {machine.get_milk_tank()}
Bohnen: Um {beans} erhöht auf {machine.get_beans()}
Wasser: Um {water} erhöht auf {machine.get_water_tank()}
""")
    except:
        print(f"Bitte gib eine korrekte Menge {ressource} an!")
    return

def create_report():
    """
    Erstellt eine Report in dem Reports Ordner
    """
    try:
        with open(file= f"Output/Reports/{datetime.datetime.now().strftime("%Y%m%d-%H%M%S")}report",
                   encoding="utf-8", mode="w") as report_obj:
            report_txt = f"""Report vom {datetime.datetime.now()}
Es sind {coffee_machine.get_cash()["Summe"]}€ in der Maschine.

Aktuelle Ressourcen: 
    Bohnen: {coffee_machine.get_beans()}g
    Hafermilch: {coffee_machine.get_milk_tank()}ml
    Wasser: {coffee_machine.get_water_tank()}ml
"""
            report_obj.write(report_txt)
    except IOError:
        print("Fehler beim Erstellen der Reportdatei")




if __name__ == "__main__":
    while True:
        #Anzeige von dem Menü
        print(create_menu_screen(menu))

        #Eingabe Aufforderung für den Nutzer
        user_input = input("Bitte wählen Sie Ihr Getränk:\n")
        user_input = user_input.lower()
        user_input = user_input.capitalize()

        #Hier wird die Zuordnung von der Benutzereingabe und den Schlüssel vorgenommen
        if user_input in menu:
            item = user_input
        elif user_input == "Off":
            print("Das Gerät wird ausgeschaltet!\n")
            break
        elif user_input == "Auffüllen":
            replenish()
            continue
        elif user_input == "Report":
            create_report()
            continue
        else:
            print("Die Eingabe konnte nicht gefunden werden!\n")
            continue

        if check_enough_ressources() is False:
            print("Es sind nicht genügend Ressourcen vorhanden")
            continue

        if payment():
            print(f"Bitteschön Ihr {item}! Für {menu[item]["preis"]:.2f}€!\n")

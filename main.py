""" Dieses ist das Hauptmodul für die Nutzun der Kaffee Maschine
"""
import datetime

class Machine:
    """Modelliert die Funktionsweise der Kaffeemaschine mithilfe ihrer Ressorcen"""
    def __init__(self):
        self.__water_tank = 2000
        self.__beans = 500
        self.__milk_tank = 1000
        self.__cash = {"0.10": 5,
                       "0.20": 5,
                       "0.50": 5,
                       "1.00": 5,
                       "2.00": 5}

    def get_water_tank(self) -> int:
        """Gibt den aktuellen Füllstand des Wassertanks zurück.
                
        Returns:
            int: Rückgabe als int mit einem Wert von 0-2000.
        """
        return self.__water_tank

    def get_beans(self) -> int:
        """Gibt den aktuellen Füllstand der Bohnen in Gramm zurück.
                        
        Returns:
            int: Rückgabe als int mit einem Wert von 0-500.
        """
        return self.__beans

    def get_milk_tank(self) -> int:
        """Gibt den aktuellen Füllstand des Milchtankes zurück.
                
        Returns:
            int: Rückgabe als int mit einem Wert von 0-1000.
        """
        return self.__milk_tank

    def get_cash(self) -> dict:
        """Gibt die aktuelle Geldmenge als Summe und die einzelenen Münzen zurück

        Returns:
            dict: Rückgabe als dict mit "Summe" als Key für die Summe
            und die Werte der Münzen für die einzelnen Münzen
        """
        summe = 0
        for coin in self.__cash.keys():
            summe += self.__cash[coin] * float(coin)

        return {
            "Summe": summe,
            **self.__cash
        }

    def get_change(self, amount: float) -> dict | bool:
        """Gibt das Rückgeld für ein Produkt zurück
            Args:
                amount (float): Wie hoch ist das Wechselgeld.

            Returns:
                dict: Rückgabe als dict mit Münzart als Key und Item als int
                bool: Rückgabe falls kein Wechselgeld vorhanden ist.
            """
        change = round(amount * 100)

        # Münzen in die richtige Reihenfolge bringen
        coins = sorted(((round(float(k) * 100), k) for k in self.__cash), reverse=True)

        #Rekursive Lösung für die Ausgabe der einzelnen Münzen
        def search(ident: int, remaining: int) -> dict | None:
            if remaining == 0: #Break Condition
                return {}
            if ident == len(coins):
                return None
            value, key = coins[ident]
            max_count = min(self.__cash[key], remaining // value)
            #Versuche alle Kombination startend bei dem größten Münze
            for count in range(max_count, -1, -1):
                # Was kann die nächste Münze noch sein
                result = search(ident + 1, remaining - count * value)
                if result is not None:
                    if count:
                        result[key] = count
                    return result
            return None

        result = search(0, change) #Start vom Algo
        # Wenn keine Ausgabe gefunden wurde
        if result is None:
            return False

        #Wenn eine möglichkeit gefunden wurde
        for key, count in result.items():
            self.__cash[key] -= count
        return result

    def set_water (self, amount: int):
        """Funktion zum Auffüllen des Wassertanks.
        
        Args:
            amount (int): Betrag um den der Wassertank gefüllt wird.
        """
        if self.__water_tank + amount <= 2000 and self.__water_tank + amount >= 0:
            self.__water_tank += amount
            return 0
        else:
            print("Wassermenge nicht korrekt!")
            return 1

    def set_beans (self, amount: int):
        """Funktion zum Auffüllen der Bohnen.
                
        Args:
            amount (int): Betrag um den die Bohnen aufgefüllt werden.
        """
        if self.__beans + amount <= 500 and self.__beans + amount >= 0:
            self.__beans += amount
            return 0
        else:
            print("Bohnenmenge nicht korrekt!")
            return 1

    def set_milk (self, amount: int):
        """Funktion zum Auffüllen des Milchtanks.
                        
        Args:
            amount (int): Betrag um den die Milch gefüllt wird.
        """
        if self.__milk_tank + amount <= 1000 and self.__milk_tank + amount >= 0:
            self.__milk_tank += amount
            return 0
        else:
            print("Milch nicht korrekt!")
            return 1

    def set_cash (self, coin: float, adding: bool):
        """Funktion um den Kassenbestand zu verändern.
                        
        Args:
            coin (float): Art der Münze deren Bestand verändert wird.
            adding (bool): Bestimmt ob gefüllt oder ausgegeben wird.
        """
        if coin in muenzen:
            if adding:
                self.__cash[f"{coin:.2f}"] += 1
            else:
                if self.__cash[f"{coin:.2f}" ] - 1 >= 0:
                    self.__cash[f"{coin:.2f}" ] -= 1
                else: print("Keine Münzrückgabe möglich.")
        else:
            print("Bitte mögliche Münze einwerfen")

class Logger:
    """
    Eine Klasse zum Loggen der einzelnen Transaktionen.
    """
    def __init__(self,
                path: str = rf"Output/ressource_logs/{datetime.datetime.now().strftime("%Y%m%d")}"):
        self.__path = path

    def log_replenish(self, milk: int, beans: int, water: int):
        """Funktion zum loggen des Auffüllen in der replenish function.

        Args:
            milk (int): Betrag um den die Milch erhöht wird
            beans (int): Betrag um den die Milch erhöht wird
            water (int): Betrag um den die Milch erhöht wird
        """
        try:
            with open(self.__path, encoding = "utf-8", mode = "a") as f:
                f.write(f"""Uhrzeit: {datetime.datetime.now().strftime("%H:%M:%S")}
Milch: Um {milk} erhöht auf {coffee_machine.get_milk_tank()}
Bohnen: Um {beans} erhöht auf {coffee_machine.get_beans()}
Wasser: Um {water} erhöht auf {coffee_machine.get_water_tank()}
""")
        except IOError:
            print("Fehler beim Betrachten der Logfile")

    def log_usage(self, milk: int, beans: int, water: int):
        """Funktion zum loggen der Ressourcennutzung.

        Args:
            milk (int): Betrag um den die Milch vermindert wird
            beans (int): Betrag um den die Milch vermindert wird
            water (int): Betrag um den die Milch vermindert wird
        """
        try:
            with open(self.__path, encoding = "utf-8", mode = "a") as f:
                f.write(f"""Uhrzeit: {datetime.datetime.now().strftime("%H:%M:%S")}
Milch: Um {milk} vermindet auf {coffee_machine.get_milk_tank()}
Bohnen: Um {beans} vermindet auf {coffee_machine.get_beans()}
Wasser: Um {water} vermindet auf {coffee_machine.get_water_tank()}
""")
        except IOError:
            print("Fehler beim Betrachten der Logfile")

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
    price = menu[item]["preis"]
    cost = price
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

    for coin in input_coins:
        coffee_machine.set_cash(coin, True)


    if cost < 0:
        change = coffee_machine.get_change(abs(cost))
        if change is False:
            print("Rückgeld kann nicht zurückgegeben werden")
            for coin in input_coins:
                coffee_machine.set_cash(coin, False)
                return False
        print(f"Hier Ihr Rückgeld von {abs(cost):.2f}€")
        for coin, count in change.items():
            print(f"{count}x{coin}€")
    coffee_machine.set_beans(menu[item]["coffee"] * -1)
    coffee_machine.set_milk(menu[item]["oat_milk"] * -1)
    coffee_machine.set_water(menu[item]["water"] * -1)
    logger.log_usage(menu[item]["oat_milk"], menu[item]["coffee"], menu[item]["water"])
    return True

def check_enough_ressources() -> bool:
    """
    Check if enough ressources are availbale in the coffee machine

    Returns:
        bool: True if there is enough
    """
    if (coffee_machine.get_beans() >= menu[item]["coffee"]
     and coffee_machine.get_milk_tank() >= menu[item]["oat_milk"]
     and coffee_machine.get_water_tank() >= menu[item]["water"]):
        return True
    return False

def replenish():
    """Füllt die Ressourcen der Machine wieder auf."""
    milk = input("Wie viel Milch wollen Sie einfüllen? \n")
    if coffee_machine.set_milk(int(milk)) == 1:
        milk = 0

    beans = input("Wie viele Gramm Bohnen wollen Sie einfüllen? \n")
    if coffee_machine.set_beans(int(beans)) == 1:
        beans = 0

    water = input("Wie viel Wasser wollen Sie einfüllen? \n")
    if coffee_machine.set_water(int(water)) == 1:
        water = 0
    logger.log_replenish(milk, beans, water)

def create_report():
    """
    Erstellt eine Report in dem Reports Ordner
    """
    try:
        with open(file=f"Output/Reports/{datetime.datetime.now().strftime("%Y%m%d-%H%M%S")}_report",
                   encoding="utf-8", mode="w") as report_obj:
            report_txt = f"""Report vom {datetime.datetime.now()}
Es sind {coffee_machine.get_cash()["Summe"]}€ in der Maschine.
(Gewinn: {coffee_machine.get_cash()["Summe"] - 19})

Kasse:
    {str(coffee_machine.get_cash())}

Aktuelle Ressourcen: 
    Bohnen: {coffee_machine.get_beans()}g
    Hafermilch: {coffee_machine.get_milk_tank()}ml
    Wasser: {coffee_machine.get_water_tank()}ml
"""
            report_obj.write(report_txt)
    except IOError:
        print("Fehler beim Erstellen der Reportdatei")

def load_menu():
    """Diese Funktion lädt die Daten für das Menu ein. 
    Es nutzt dabei die csv unter der Addresse Output/prices.csv
    Es steht im Format Getränk,Preis,Wasser,Hafermilch,Caffee
    """
    try:
        with open(r"Output/prices.csv", mode="r", encoding="utf-8") as f:
            for line in f:
                segments = line.split(",")
                if segments[0] in menu:
                    try:
                        menu[segments[0]]["preis"] = float(segments[1])
                        menu[segments[0]]["water"] = int(segments[2])
                        menu[segments[0]]["oat_milk"] = int(segments[3])
                        menu[segments[0]]["coffee"] = int(segments[4])
                    except ValueError:
                        print("Fehler bei der Konvertierung der Daten in der .csv")
    except IOError:
        print("Es wurde unter Output/prices.csv keine Datei mit den Preisen gefunden")


# Das Initiale Menü
coffee_machine = Machine()

menu = {
    "Latte" : {"preis": 5.00, "water": 100, "oat_milk": 250, "coffee": 25},
    "Espresso" : {"preis": 3.00, "water": 50, "oat_milk": 0, "coffee": 20},
    "Cappuccino" : {"preis": 4.50, "water": 250, "oat_milk": 250, "coffee": 25}
}

muenzen = [0.10, 0.20, 0.50, 1.00, 2.00]


logger = Logger()

if __name__ == "__main__":
    load_menu()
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

from Ship import Ship
from ShipMenu import ShipMenu


class Main:
    @staticmethod
    def main():
        print("--- 1. Создание кораблей (конструкторы) ---")
        ship1 = Ship()
        ship2 = Ship("Аврора", "Крейсер", 6730)

        ship1.show_info()
        ship2.show_info()

        print("\n--- 2. Проверка изменения свойств ---")
        ship1.name = "Мир"
        ship1.ship_type = "Парусник"
        ship1.displacement = 2200
        ship1.show_info()

        print("\n--- 3. Проверка погрузки и разгрузки ---")
        ship1.load_cargo(300)
        ship1.unload_cargo(100)

        print("\n--- 4. Проверка операторов ---")
        print(f"Печать ship1: {ship1}")
        print(f"Печать ship2: {ship2}")
        print(f"ship1 > ship2: {ship1 > ship2}")
        print(f"ship1 == ship2: {ship1 == ship2}")

        print("\n--- 5. Запуск меню ---")
        menu = ShipMenu([ship1, ship2])
        menu.start()


if __name__ == "__main__":
    Main.main()
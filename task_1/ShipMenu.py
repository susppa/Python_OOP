from Ship import Ship


class ShipMenu:
    def __init__(self, ships: list):
        self.ships = ships
        self.current_ship = ships[0]

    def start(self):
        print("Добро пожаловать в меню управления флотом!")

        while True:
            print(f"\n==========================================")
            print(f"АКТИВНЫЙ КОРАБЛЬ: {self.current_ship.name} ({self.current_ship.ship_type})")
            print(f"==========================================")
            print("1. Показать информацию о текущем корабле")
            print("2. Изменить название")
            print("3. Изменить тип")
            print("4. Изменить водоизмещение")
            print("5. Погрузить груз")
            print("6. Сгрузить груз")
            print("7. Переключить активный корабль")
            print("0. Завершить работу")

            choice = input("\nВыберите действие (0-7): ")

            match choice:

                case "0":
                    print("Работа программы завершена.")
                    break

                case "1":
                    self.current_ship.show_info()

                case "2":
                    self.current_ship.name = input("Введите новое название: ")

                case "3":
                    self.current_ship.ship_type = input("Введите новый тип: ")

                case "4":
                    disp = input("Введите новое водоизмещение (т): ")
                    if disp.isdigit():
                        self.current_ship.displacement = int(disp)
                    else:
                        print("Ошибка: водоизмещение должно быть целым положительным числом!")

                case "5":
                    weight = input("Сколько тонн груза погрузить? ")
                    if weight.isdigit():
                        self.current_ship.load_cargo(int(weight))
                    else:
                        print("Ошибка: вес должен быть числом!")

                case "6":
                    weight = input("Сколько тонн груза сгрузить? ")
                    if weight.isdigit():
                        self.current_ship.unload_cargo(int(weight))
                    else:
                        print("Ошибка: вес должен быть числом!")

                case "7":
                    print("\nСписок доступных кораблей:")
                    for i in range(len(self.ships)):
                        print(f"  [{i + 1}] {self.ships[i].name}")

                    num = input("Введите номер корабля: ")
                    if num.isdigit() and 1 <= int(num) <= len(self.ships):
                        self.current_ship = self.ships[int(num) - 1]
                        print(f"Выбран корабль: {self.current_ship.name}")
                    else:
                        print("Ошибка: корабля с таким номером нет!")

                case _:
                    print("Неизвестный пункт меню! Введите цифру от 0 до 7.")
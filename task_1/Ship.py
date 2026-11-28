class Ship:
    def __init__(self, name: str = "Без названия", ship_type: str = "Не указан", displacement: int = 1):
        self.name = name
        self.ship_type = ship_type
        self.displacement = displacement


    def __str__(self):
        return f"Корабль: '{self.name}' ({self.ship_type}), водоизмещение: {self.displacement}"

    def __gt__(self, other: "Ship") -> bool:
        if not isinstance(other, Ship):
            return False
        return self.displacement > other.displacement

    def __lt__(self, other: "Ship") -> bool:
        if not isinstance(other, Ship):
            return False
        return self.displacement < other.displacement

    def __eq__(self, other: "Ship") -> bool:
        if not isinstance(other, Ship):
            return False
        return self.displacement == other.displacement

    def show_info(self) -> None:
        print(f"Корабль: {self.name} | Тип: {self.ship_type} | Водоизмещение: {self.displacement}")

    def load_cargo(self, weight: int) -> None:
        '''Погрузка груза: увеличивает водоизмещение'''
        if weight <= 0:
            print("Ошибка: вес погружаемого груза должен быть больше 0!")
            return
        self.displacement += weight
        print(f"На корабль '{self.name}' загружено {weight} тонн груза, текущее водоизмещение: {self.displacement}")

    def unload_cargo(self, weight: int) -> None:
        '''Разгрузка груза: уменьшает водоизмещение'''
        if weight <= 0:
            print("Ошибка: вес разгружаемого груза должен быть больше 0!")
            return
        if weight > self.displacement:
            print(f"Ошибка: нельзя сгрузить {weight} тонн, водоизмещение должно быть больше нуля!")
            return
        self.displacement -= weight
        print(f"С корабля '{self.name}' выгружено {weight} тонн груза, текущее водоизмещение: {self.displacement}")

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        if not value.strip():
            print("Ошибка: имя корабля не может быть пустым!")
            return
        self.__name = value

    @property
    def ship_type(self) -> str:
        return self.__ship_type

    @ship_type.setter
    def ship_type(self, value: str) -> None:
        if not value.strip():
            print("Ошибка: тип корабля не может быть пустым!")
            return
        self.__ship_type = value

    @property
    def displacement(self) -> int:
        return self.__displacement

    @displacement.setter
    def displacement(self, value: int) -> None:
        if value <= 0:
            print("Водоизмещение корабля должно быть больше 0!")
            return
        self.__displacement = value

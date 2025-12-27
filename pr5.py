# ========================
# Завдання 1: Створення класу і об'єктів
# ========================

class Animal:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def make_sound(self):
        print(f"{self.name} ({self.species}) видає звук!")

# Створення об'єктів класу Animal
dog = Animal("Бім", "собака", 3)
cat = Animal("Мурчик", "кіт", 2)

# Виклик методу make_sound()
dog.make_sound()
cat.make_sound()


# ========================
# Завдання 2: Робота з об'єктами
# ========================

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

# Створення об'єктів класу Rectangle
rect1 = Rectangle(5, 10)
rect2 = Rectangle(3, 7)

# Обчислення і виведення площ
print(f"Площа першого прямокутника: {rect1.calculate_area()}")
print(f"Площа другого прямокутника: {rect2.calculate_area()}")


# ========================
# Завдання 3: Наслідування
# ========================

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year


class Car(Vehicle):
    def __init__(self, make, model, year, fuel_type):
        super().__init__(make, model, year)
        self.fuel_type = fuel_type

    def start_engine(self):
        print(f"Автомобіль {self.make} {self.model} запускає двигун на {self.fuel_type}.")


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, engine_capacity):
        super().__init__(make, model, year)
        self.engine_capacity = engine_capacity

    def wheelie(self):
        print(f"{self.make} {self.model} виконує вілі на {self.engine_capacity} см³!")


class Bicycle(Vehicle):
    def __init__(self, make, model, year, gear_count):
        super().__init__(make, model, year)
        self.gear_count = gear_count

    def ring_bell(self):
        print(f"{self.make} {self.model} дзвонить у дзвіночок з {self.gear_count} передачами!")


# Створення об'єктів підкласів
car = Car("Toyota", "Corolla", 2020, "бензин")
motorcycle = Motorcycle("Yamaha", "MT-07", 2021, 689)
bicycle = Bicycle("Trek", "FX 3", 2022, 21)

# Виклик методів
car.start_engine()
motorcycle.wheelie()
bicycle.ring_bell()


# ========================
# Завдання 4: Поліморфізм
# ========================

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Це {self.make} {self.model} {self.year} року виробництва.")


class Car(Vehicle):
    def __init__(self, make, model, year, fuel_type):
        super().__init__(make, model, year)
        self.fuel_type = fuel_type

    def display_info(self):
        print(f"Автомобіль: {self.make} {self.model} ({self.year}), тип пального: {self.fuel_type}.")


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, engine_capacity):
        super().__init__(make, model, year)
        self.engine_capacity = engine_capacity

    def display_info(self):
        print(f"Мотоцикл: {self.make} {self.model} ({self.year}), об’єм двигуна: {self.engine_capacity} см³.")


class Bicycle(Vehicle):
    def __init__(self, make, model, year, gear_count):
        super().__init__(make, model, year)
        self.gear_count = gear_count

    def display_info(self):
        print(f"Велосипед: {self.make} {self.model} ({self.year}), кількість передач: {self.gear_count}.")


# Список об'єктів різних видів транспорту
vehicles = [
    Car("BMW", "X5", 2022, "дизель"),
    Motorcycle("Honda", "CBR600RR", 2019, 600),
    Bicycle("Giant", "Escape 3", 2023, 18)
]

# Виклик методу display_info() для кожного
for v in vehicles:
    v.display_info()

# -*- coding: utf-8 -*-
"""Практическая работа № 4. Полиморфизм, перегрузка операторов, abc."""

import math
from abc import ABC, abstractmethod


# ================= БЛОК 1. ПОЛИМОРФИЗМ (ЗАДАНИЯ 1–5) =================

class Cat:
    """Кошка: утиная типизация, собственный метод speak()."""

    def speak(self):
        return "Мяу"


class Robot:
    """Робот: не связан с Cat, но тоже умеет speak()."""

    def speak(self):
        return "Бип-буп"


class Human:
    """Человек: третий независимый класс с методом speak()."""

    def speak(self):
        return "Привет, я человек"


def task1():
    print("=== Задание 1 ===")
    print("Задание 1. Утиная типизация")
    participants = [Cat(), Robot(), Human(), "строка"]
    for participant in participants:
        try:
            print(participant.speak())
        except AttributeError as error:
            print(f"AttributeError: {error}")
    print("Комментарий: duck typing проверяет наличие метода при вызове, "
          "а не тип объекта.")


class Bird:
    """Птица: общий базовый класс с методом move()."""

    def __init__(self, name):
        self.name = name

    def move(self):
        return "Перемещается"


class Sparrow(Bird):
    """Воробей: переопределяет move()."""

    def move(self):
        return "Летит"


class Penguin(Bird):
    """Пингвин: переопределяет move() по-своему."""

    def move(self):
        return "Плавает"


def task2():
    print("=== Задание 2 ===")
    print("Задание 2. Полиморфизм подтипов")
    birds = [Sparrow("Воробей"), Penguin("Пингвин"), Bird("Птица")]
    for bird in birds:
        print(f"{bird.name}: {bird.move()}")
    print(isinstance(birds[0], Bird), isinstance(birds[1], Bird))
    print("Комментарий: наследники переопределяют move(), "
          "а наследование задаёт общий интерфейс.")


def speak_all(participants):
    """Вызывает speak() у каждого участника без проверки типов."""
    for participant in participants:
        print(participant.speak())


class Car:
    """Машина: новый класс, который заработал со speak_all() без правок."""

    def speak(self):
        return "Вр-р-р двигателя"


def task3():
    print("=== Задание 3 ===")
    print("Задание 3. Полиморфная функция")
    speak_all([Cat(), Robot(), Human(), Car()])
    print("Комментарий: функция не меняется при добавлении нового класса "
          "с методом speak().")


class Book:
    """Книга: человекочитаемое и отладочное представления."""

    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} — {self.author}"

    def __repr__(self):
        return f"Book('{self.title}')"


def task4():
    print("=== Задание 4 ===")
    print("Задание 4. __str__ и __repr__")
    books = [
        Book("Мастер и Маргарита", "М. Булгаков"),
        Book("1984", "Дж. Оруэлл"),
        Book("Питон для начинающих", "А. Учебников"),
    ]
    for book in books:
        print(book)
    print(books)
    print("Комментарий: print(book) вызывает __str__, "
          "а print(books) — __repr__ элементов списка.")


class Item:
    """Товар с фиксированной ценой."""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def total(self):
        return self.price

    def __repr__(self):
        return f"Item({self.name!r}, {self.price})"


class Service:
    """Услуга: стоимость зависит от ставки и часов."""

    def __init__(self, name, hourly_rate, hours):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours = hours

    def total(self):
        return self.hourly_rate * self.hours

    def __repr__(self):
        return f"Service({self.name!r}, {self.hourly_rate}, {self.hours})"


def task5():
    print("=== Задание 5 ===")
    print("Задание 5. Полиморфные агрегаты")
    items = [
        Item("Ноутбук", 80000),
        Service("Ремонт", 1500, 2),
        Item("Мышь", 1200),
        Service("Настройка", 2000, 1.5),
        Item("Кабель", 300),
    ]
    total = sum(item.total() for item in items)
    most_expensive = max(items, key=lambda item: item.total())
    over_1000 = [item for item in items if item.total() > 1000]
    print(f"Сумма: {total:.2f}")
    print(f"Самая дорогая: {most_expensive.name} — "
          f"{most_expensive.total():.2f}")
    print(f"Дороже 1000: {[item.name for item in over_1000]}")
    print("Комментарий: все операции используют единый контракт total(), "
          "проверок isinstance нет.")


# ================= БЛОК 2. ПЕРЕГРУЗКА ОПЕРАТОРОВ (ЗАДАНИЯ 6–10) =================

class Vector2D:
    """Вектор на плоскости с перегруженными операциями."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented
        return Vector2D(self.x * number, self.y * number)

    def __neg__(self):
        return Vector2D(-self.x, -self.y)

    def __eq__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __str__(self):
        return f"Vector2D({self.x}, {self.y})"


def task6():
    print("=== Задание 6 ===")
    print("Задание 6. Vector2D: базовые операции")
    v1 = Vector2D(1, 2)
    v2 = Vector2D(3, -1)
    print(v1 + v2)
    print(v1 - v2)
    print(v1 == Vector2D(1, 2))
    print(abs(v2))
    print(v1)
    print("Соответствие: + — __add__, - — __sub__, == — __eq__, "
          "abs — __abs__, print — __str__.")


def task7():
    print("=== Задание 7 ===")
    print("Задание 7. Vector2D: расширение операций")
    v = Vector2D(2, -3)
    print(v * 3)
    print(-v)
    try:
        print(v * "текст")
    except TypeError as error:
        print(f"TypeError: {error}")
    print("Комментарий: __mul__ вернул NotImplemented, поэтому Python "
          "попробовал отражённую операцию и поднял TypeError; "
          "исходный вектор не изменился.")


class Money:
    """Денежная сумма: операции только в одной валюте."""

    def __init__(self, amount, currency="руб."):
        if amount < 0:
            raise ValueError("Сумма не может быть отрицательной")
        self.amount = round(float(amount), 2)
        self.currency = currency

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Сравнивать можно только одинаковые валюты")
        return self.amount == other.amount

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Сравнивать можно только одинаковые валюты")
        return self.amount < other.amount

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Складывать можно только одинаковые валюты")
        return Money(self.amount + other.amount, self.currency)

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"


def task8():
    print("=== Задание 8 ===")
    print("Задание 8. Money: сравнение, хеширование, сложение")
    wallet = [Money(150), Money(50), Money(300), Money(100)]
    print([str(money) for money in sorted(wallet)])
    total = Money(0)
    for money in wallet:
        total = total + money
    print(total)
    try:
        print(Money(100, "USD") < Money(100, "EUR"))
    except ValueError as error:
        print(f"ValueError: {error}")
    wallet_map = {Money(100): "стипендия"}
    print(wallet_map[Money(100)])
    print("Комментарий: __hash__ согласован с __eq__, поэтому Money "
          "работает как ключ словаря.")


class Track:
    """Музыкальный трек."""

    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __str__(self):
        return f"{self.title} — {self.artist}"

    def __repr__(self):
        return f"Track({self.title!r}, {self.artist!r})"


class Playlist:
    """Плейлист с контейнерными протоколами."""

    def __init__(self, name="Плейлист"):
        self.name = name
        self.tracks = []

    def add(self, track):
        self.tracks.append(track)

    def __len__(self):
        return len(self.tracks)

    def __getitem__(self, index):
        return self.tracks[index]

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        merged = Playlist(f"{self.name} + {other.name}")
        merged.tracks = self.tracks + other.tracks
        return merged

    def __str__(self):
        return f"{self.name}: " + ", ".join(str(track) for track in self.tracks)


def task9():
    print("=== Задание 9 ===")
    print("Задание 9. Playlist: контейнерные протоколы")
    rock = Playlist("Рок")
    rock.add(Track("We Will Rock You", "Queen"))
    rock.add(Track("Highway to Hell", "AC/DC"))
    jazz = Playlist("Джаз")
    jazz.add(Track("Take Five", "Dave Brubeck"))
    print(len(rock))
    print(rock[0])
    print(rock[-1])
    print(rock + jazz)
    for track in rock:
        print(track)
    print("Комментарий: len(), индексация и for работают через "
          "__len__ и __getitem__; __add__ возвращает новый плейлист.")


class Duration:
    """Длительность в минутах и секундах."""

    def __init__(self, minutes, seconds):
        total_seconds = minutes * 60 + seconds
        self.minutes, self.seconds = divmod(total_seconds, 60)

    def total_seconds(self):
        return self.minutes * 60 + self.seconds

    def __add__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return Duration(0, self.total_seconds() + other.total_seconds())

    def __sub__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        difference = self.total_seconds() - other.total_seconds()
        if difference < 0:
            raise ValueError("Результат вычитания не может быть отрицательным")
        return Duration(0, difference)

    def __eq__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return self.total_seconds() == other.total_seconds()

    def __lt__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return self.total_seconds() < other.total_seconds()

    def __str__(self):
        return f"{self.minutes}:{self.seconds:02d}"


def task10():
    print("=== Задание 10 ===")
    print("Задание 10. Duration: семантика времени")
    first = Duration(2, 50)
    second = Duration(1, 20)
    print(first + second)
    try:
        print(second - first)
    except ValueError as error:
        print(f"ValueError: {error}")
    durations = [Duration(3, 45), Duration(0, 30), Duration(2, 10),
                 Duration(1, 59)]
    print([str(duration) for duration in sorted(durations)])
    print("Комментарий: сложение нормализует секунды, вычитание защищено "
          "проверкой, сортировка использует __lt__.")


# ================= БЛОК 3. АБСТРАКТНЫЕ КЛАССЫ (ЗАДАНИЯ 11–15) =================

class Shape(ABC):
    """Абстрактная фигура: обязательные area() и perimeter()."""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        ...

    @abstractmethod
    def perimeter(self):
        ...

    def describe(self):
        return (f"{self.name}: площадь {self.area():.2f}, "
                f"периметр {self.perimeter():.2f}")


class Circle(Shape):
    """Круг."""

    def __init__(self, radius):
        super().__init__("Круг")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    """Прямоугольник."""

    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Triangle(Shape):
    """Треугольник: площадь по формуле Герона."""

    def __init__(self, a, b, c):
        super().__init__("Треугольник")
        self.a, self.b, self.c = a, b, c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c


class BrokenShape(Shape):
    """Незавершённый наследник: perimeter() не реализован."""

    def area(self):
        return 0.0


def task11():
    print("=== Задание 11 ===")
    print("Задание 11. Shape(ABC): базовая иерархия")
    shapes = [Circle(2), Rectangle(3, 4)]
    for shape in shapes:
        print(shape.describe())
    try:
        Shape("X")
    except TypeError as error:
        print(f"TypeError: {error}")
    print("Комментарий: ошибка возникает при создании экземпляра, "
          "а не при вызове метода.")


def task12():
    print("=== Задание 12 ===")
    print("Задание 12. Triangle и незавершённый наследник")
    shapes = [Circle(2), Rectangle(3, 4), Triangle(3, 4, 5),
              Rectangle(2, 5)]
    for shape in shapes:
        print(shape.describe())
    try:
        BrokenShape("X")
    except TypeError as error:
        print(f"TypeError: {error}")
    print("Комментарий: ABC защищает от классов, в которых остались "
          "нереализованные abstractmethod.")


class Figure(ABC):
    """Фигура с абстрактным свойством area."""

    @property
    @abstractmethod
    def area(self):
        ...

    def describe(self):
        return f"{type(self).__name__}: площадь {self.area:.2f}"


class RectangleF(Figure):
    """Прямоугольник с area как свойством."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height


class CircleF(Figure):
    """Круг с area как свойством."""

    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return math.pi * self.radius ** 2


def task13():
    print("=== Задание 13 ===")
    print("Задание 13. Абстрактное свойство")
    figures = [RectangleF(3, 4), CircleF(2)]
    for figure in figures:
        print(figure.area)
        print(figure.describe())
    try:
        Figure()
    except TypeError as error:
        print(f"TypeError: {error}")
    print("Комментарий: @property стоит выше @abstractmethod, "
          "поэтому area читается как атрибут.")


class Payment(ABC):
    """Абстрактный платёж: общий account и обязательные pay/refund."""

    def __init__(self, account):
        self.account = account
        self.paid = 0.0

    @abstractmethod
    def pay(self, amount):
        ...

    @abstractmethod
    def refund(self, amount):
        ...

    def info(self):
        return (f"{type(self).__name__} {self.account}: "
                f"накоплено {self.paid:.2f}")


class CardPayment(Payment):
    """Оплата картой с проверкой баланса."""

    def __init__(self, account, balance):
        super().__init__(account)
        self.balance = balance

    def pay(self, amount):
        if amount > self.balance:
            raise ValueError("Недостаточно средств на карте")
        self.balance -= amount
        self.paid += amount
        return amount

    def refund(self, amount):
        self.balance += amount
        self.paid -= amount
        return amount


class CryptoPayment(Payment):
    """Оплата криптовалютой с конвертацией по курсу."""

    def __init__(self, account, rate):
        super().__init__(account)
        self.rate = rate

    def pay(self, amount):
        converted = amount / self.rate
        self.paid += converted
        return converted

    def refund(self, amount):
        converted = amount / self.rate
        self.paid -= converted
        return converted


def process(payments, amount):
    """Полиморфно проводит оплату через все платежи."""
    for payment in payments:
        print(f"{payment.pay(amount):.2f}", payment.info())


def task14():
    print("=== Задание 14 ===")
    print("Задание 14. Payment: интерфейс как контракт")
    payments = [CardPayment("Иванов", 5000), CryptoPayment("Петров", 90)]
    process(payments, 1000)
    print(isinstance(payments[0], Payment))
    try:
        Payment("X")
    except TypeError as error:
        print(f"TypeError: {error}")
    try:
        CardPayment("Сидоров", 100).pay(500)
    except ValueError as error:
        print(f"ValueError: {error}")
    print("Комментарий: process() не знает конкретных классов, "
          "ему достаточно контракта Payment.")


class Storage:
    """Контракт без abc: метод-заглушка."""

    def save(self, data):
        raise NotImplementedError("Реализуйте save в наследнике")


class MemoryStorage(Storage):
    """Хранит данные в списке."""

    def __init__(self):
        self.data = []

    def save(self, data):
        self.data.append(data)
        print(f"MemoryStorage: сохранено {data!r}, всего {len(self.data)}")


class FileStorage(Storage):
    """Имитирует запись в файл."""

    def save(self, data):
        print(f"FileStorage: записано {data!r}")


def task15():
    print("=== Задание 15 ===")
    print("Задание 15. Контракт без abc: NotImplementedError")
    try:
        Storage().save("данные")
    except NotImplementedError as error:
        print(f"NotImplementedError: {error}")
    memory = MemoryStorage()
    memory.save("первая запись")
    memory.save("вторая запись")
    FileStorage().save("отчёт")
    print("Комментарий: NotImplementedError возникает при вызове, "
          "а ABC — при создании экземпляра.")


# ================= БЛОК 4. ПОЛИМОРФНАЯ ОБРАБОТКА (ЗАДАНИЯ 16–18) =================

def task16():
    print("=== Задание 16 ===")
    print("Задание 16. Ведомость фигур")
    shapes = [Circle(1), Rectangle(2, 3), Triangle(3, 4, 5),
              Circle(2.5), Rectangle(1, 5), Triangle(5, 5, 6)]
    for shape in shapes:
        print(shape.describe())
    by_area = sorted(shapes, key=lambda shape: shape.area())
    print("По возрастанию площади:",
          [f"{shape.name} {shape.area():.2f}" for shape in by_area])
    print(f"Суммарная площадь: {sum(shape.area() for shape in shapes):.2f}")
    largest = max(shapes, key=lambda shape: shape.area())
    print(f"Самая большая: {largest.name} — {largest.area():.2f}")
    print("Комментарий: обработка идёт через абстрактный Shape, "
          "isinstance не используется.")


def task17():
    print("=== Задание 17 ===")
    print("Задание 17. Кошелёк с суммами")
    wallet = [Money(150, "руб."), Money(50, "руб."), Money(300, "руб."),
              Money(100, "USD"), Money(20, "USD"), Money(70, "USD")]
    rubles = [money for money in wallet if money.currency == "руб."]
    print([str(money) for money in rubles])
    total = Money(0, "руб.")
    for money in rubles:
        total = total + money
    print(total)
    print([str(money) for money in sorted(rubles)])
    dollars = [money for money in wallet if money.currency == "USD"]
    print([str(money) for money in sorted(dollars)])
    try:
        print(wallet.index(Money(100, "USD")))
    except ValueError as error:
        print(f"ValueError: {error}")
    print(dollars.index(Money(100, "USD")))
    print("Комментарий: в смешанном списке index() сравнивает валюты и "
          "получает ValueError; в списке долларов index() находит объект "
          "через перегруженный __eq__.")


class TrackD:
    """Трек с длительностью."""

    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration

    def __str__(self):
        return f"{self.title} — {self.artist} ({self.duration})"


class PlaylistD:
    """Плейлист с суммарной длительностью и сортировкой по ней."""

    def __init__(self, name="Плейлист"):
        self.name = name
        self.tracks = []

    def add(self, track):
        self.tracks.append(track)

    def __len__(self):
        return len(self.tracks)

    def __getitem__(self, index):
        return self.tracks[index]

    def __add__(self, other):
        if not isinstance(other, PlaylistD):
            return NotImplemented
        merged = PlaylistD(f"{self.name} + {other.name}")
        merged.tracks = self.tracks + other.tracks
        return merged

    def total_duration(self):
        total = Duration(0, 0)
        for track in self.tracks:
            total = total + track.duration
        return total

    def sorted_by_duration(self):
        return sorted(self.tracks, key=lambda track: track.duration)

    def __str__(self):
        return f"{self.name}: " + ", ".join(str(track) for track in self.tracks)


def task18():
    print("=== Задание 18 ===")
    print("Задание 18. Плейлист-проект")
    first = PlaylistD("Первый")
    first.add(TrackD("Песня 1", "Исполнитель 1", Duration(3, 45)))
    first.add(TrackD("Песня 2", "Исполнитель 2", Duration(2, 10)))
    second = PlaylistD("Второй")
    second.add(TrackD("Песня 3", "Исполнитель 3", Duration(1, 59)))
    second.add(TrackD("Песня 4", "Исполнитель 4", Duration(4, 5)))
    merged = first + second
    print(merged.total_duration())
    for track in merged.sorted_by_duration():
        print(track)
    print("Комментарий: объединение возвращает новый плейлист, "
          "сортировка использует перегруженный __lt__ Duration.")


# ================= БЛОК 5. ЗАДАНИЕ 19* =================

class CashPayment(Payment):
    """Наличная оплата."""

    def pay(self, amount):
        self.paid += amount
        return amount

    def refund(self, amount):
        self.paid -= amount
        return amount


def task19():
    print("=== Задание 19 ===")
    print("Задание 19*. Полиморфная система платежей с фабрикой")
    factory = {"card": CardPayment, "crypto": CryptoPayment,
               "cash": CashPayment}
    specs = [
        ("card", "Иванов", 5000),
        ("crypto", "Петров", 90),
        ("cash", "Сидоров"),
    ]
    payments = [factory[code](*args) for code, *args in specs]
    for payment in payments:
        payment.pay(1000)
        payment.refund(200)
        print(payment.info())
    try:
        CardPayment("Орлов", 100).pay(500)
    except ValueError as error:
        print(f"ValueError: {error}")
    print("Комментарий: фабрика выбирает класс по строковому коду без if, "
          "а pay()/refund() работают полиморфно.")


TASKS = [
    ("Задание 1", task1), ("Задание 2", task2), ("Задание 3", task3),
    ("Задание 4", task4), ("Задание 5", task5), ("Задание 6", task6),
    ("Задание 7", task7), ("Задание 8", task8), ("Задание 9", task9),
    ("Задание 10", task10), ("Задание 11", task11), ("Задание 12", task12),
    ("Задание 13", task13), ("Задание 14", task14), ("Задание 15", task15),
    ("Задание 16", task16), ("Задание 17", task17), ("Задание 18", task18),
    ("Задание 19", task19),
]


if __name__ == "__main__":
    for name, function in TASKS:
        function()

#Гладиков Роман ИТ-5

# Класс для четырехугольника
class Quadrilateral:
    def __init__(self, a, b, c, d):
        # Проверяем, что все стороны положительные
        if a <= 0 or b <= 0 or c <= 0 or d <= 0:
            raise ValueError("Стороны должны быть больше 0")

        # Проверяем, что из этих сторон можно сделать четырехугольник
        # Самая большая сторона должна быть меньше суммы трех других
        sides = [a, b, c, d]
        max_side = max(sides)
        sum_other = sum(sides) - max_side

        if max_side >= sum_other:
            raise ValueError("Такой четырехугольник не может существовать")

        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def perimeter(self):
        # Периметр = сумма всех сторон
        return self.a + self.b + self.c + self.d


# Класс для прямоугольника (наследуется от четырехугольника)
class Rectangle(Quadrilateral):
    def __init__(self, length, width):
        # Проверяем, что стороны положительные
        if length <= 0 or width <= 0:
            raise ValueError("Стороны должны быть больше 0")

        # У прямоугольника противоположные стороны равны
        # Поэтому передаем: length, width, length, width
        super().__init__(length, width, length, width)

        self.length = length
        self.width = width


# Класс для квадрата (наследуется от прямоугольника)
class Square(Rectangle):
    def __init__(self, side):
        # Проверяем, что сторона положительная
        if side <= 0:
            raise ValueError("Сторона должна быть больше 0")

        # У квадрата все стороны равны
        # Поэтому передаем: side, side (как для прямоугольника)
        super().__init__(side, side)

        self.side = side


# ДЕМОНСТРАЦИЯ РАБОТЫ ПРОГРАММЫ
print("=== ДЕМОНСТРАЦИЯ РАБОТЫ ПРОГРАММЫ ===")
print()

print("1. Создаем обычный четырехугольник со сторонами 2, 3, 4, 5:")
try:
    quad = Quadrilateral(2, 3, 4, 5)
    print(f"   Успешно! Периметр = {quad.perimeter()}")
except Exception as e:
    print(f"   Ошибка: {e}")

print()

print("2. Создаем прямоугольник 4x6:")
try:
    rect = Rectangle(4, 6)
    print(f"   Успешно! Периметр = {rect.perimeter()}")
except Exception as e:
    print(f"   Ошибка: {e}")

print()

print("3. Создаем квадрат со стороной 5:")
try:
    sq = Square(5)
    print(f"   Успешно! Периметр = {sq.perimeter()}")
except Exception as e:
    print(f"   Ошибка: {e}")

print()

print("4. Показываем, что квадрат наследуется от всех классов:")
square = Square(3)
print(f"   Квадрат - это Quadrilateral? {isinstance(square, Quadrilateral)}")
print(f"   Квадрат - это Rectangle? {isinstance(square, Rectangle)}")
print(f"   Квадрат - это Square? {isinstance(square, Square)}")

print()
print("=" * 50)
print()

# ТЕСТЫ ДЛЯ ПРОВЕРКИ
print("=== ТЕСТЫ ДЛЯ ПРОВЕРКИ ===")
print()

print("ТЕСТ 1: Проверка ошибок")
print("Пробуем создать четырехугольник с отрицательной стороной:")
try:
    bad_quad = Quadrilateral(1, 2, -3, 4)
except Exception as e:
    print(f"   ✓ Правильно отклонил: {e}")

print()

print("Пробуем создать невозможный четырехугольник (1,1,1,10):")
try:
    bad_quad2 = Quadrilateral(1, 1, 1, 10)
except Exception as e:
    print(f"   ✓ Правильно отклонил: {e}")

print()

print("Пробуем создать прямоугольник с нулевой стороной:")
try:
    bad_rect = Rectangle(0, 5)
except Exception as e:
    print(f"   ✓ Правильно отклонил: {e}")

print()

print("ТЕСТ 2: Проверка расчетов")
print("Создаем несколько фигур и проверяем периметры:")

# Список фигур для теста
test_figures = [
    ("Четырехугольник(1,2,2,3)", Quadrilateral(1, 2, 2, 3)),
    ("Прямоугольник(4,5)", Rectangle(4, 5)),
    ("Квадрат(6)", Square(6))
]

for name, figure in test_figures:
    perimeter = figure.perimeter()
    print(f"   {name}: периметр = {perimeter}")

print()
print("=== ВСЕ ПРОВЕРКИ ЗАВЕРШЕНЫ ===")
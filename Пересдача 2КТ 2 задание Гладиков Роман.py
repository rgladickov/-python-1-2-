#Гладиков Роман

from collections import deque


def find_connected_component():
    # Чтение входных данных
    try:
        # Чтение N и S
        first_line = input().split()
        if len(first_line) < 2:
            print("Ошибка: недостаточно данных в первой строке")
            return

        N = int(first_line[0])
        S = int(first_line[1])

        # Проверка корректности N и S
        if not (1 <= N <= 100):
            print("Ошибка: N должно быть в диапазоне от 1 до 100")
            return

        if not (1 <= S <= N):
            print("Ошибка: S должно быть в диапазоне от 1 до N")
            return

        # Чтение матрицы смежности
        matrix = []
        for i in range(N):
            row = list(map(int, input().split()))
            if len(row) != N:
                print(f"Ошибка: строка {i + 1} должна содержать {N} чисел")
                return
            matrix.append(row)

        # Проверка матрицы на симметричность (для неориентированного графа)
        for i in range(N):
            for j in range(N):
                if matrix[i][j] != matrix[j][i]:
                    print("Ошибка: матрица смежности должна быть симметричной")
                    return
                if matrix[i][j] not in [0, 1]:
                    print("Ошибка: матрица должна содержать только 0 и 1")
                    return

    except ValueError:
        print("Ошибка: неверный формат данных")
        return
    except Exception as e:
        print(f"Ошибка при чтении данных: {e}")
        return

    # Поиск компоненты связности с использованием BFS
    visited = [False] * N
    component = []

    # Нумерация вершин с 0 в программе, но пользователь вводит с 1
    start_vertex = S - 1

    # BFS обход
    queue = deque([start_vertex])
    visited[start_vertex] = True

    while queue:
        current = queue.popleft()
        component.append(current + 1)  # Возвращаем к нумерации с 1

        # Добавляем всех непосещенных соседей
        for neighbor in range(N):
            if matrix[current][neighbor] == 1 and not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)

    # Сортировка вершин для красивого вывода
    component.sort()

    # Вывод результата
    print(len(component))
    print(" ".join(map(str, component)))


def test_connected_component():
    """Функция для тестирования решения"""
    print("\n=== ТЕСТИРОВАНИЕ ===")

    # Тест 1: Простой связный граф
    print("Тест 1: Простой связный граф")
    test_input_1 = [
        "3 1",
        "0 1 0",
        "1 0 1",
        "0 1 0"
    ]
    print("Ожидается: 3, 1 2 3")
    run_test(test_input_1)

    # Тест 2: Несвязный граф
    print("\nТест 2: Несвязный граф")
    test_input_2 = [
        "4 1",
        "0 1 0 0",
        "1 0 0 0",
        "0 0 0 1",
        "0 0 1 0"
    ]
    print("Ожидается: 2, 1 2")
    run_test(test_input_2)

    # Тест 3: Одна вершина
    print("\nТест 3: Одна вершина")
    test_input_3 = [
        "1 1",
        "0"
    ]
    print("Ожидается: 1, 1")
    run_test(test_input_3)

    # Тест 4: Полный граф
    print("\nТест 4: Полный граф K3")
    test_input_4 = [
        "3 2",
        "0 1 1",
        "1 0 1",
        "1 1 0"
    ]
    print("Ожидается: 3, 1 2 3")
    run_test(test_input_4)


def run_test(test_input):
    """Запуск теста с заданным входом"""
    import sys
    from io import StringIO

    # Сохраняем оригинальный stdin
    original_stdin = sys.stdin

    try:
        # Перенаправляем stdin на тестовые данные
        sys.stdin = StringIO('\n'.join(test_input))
        find_connected_component()
    finally:
        # Восстанавливаем оригинальный stdin
        sys.stdin = original_stdin


def main():
    print("=== Поиск компоненты связности в графе ===")
    print("Формат ввода:")
    print("N S")
    print("a11 a12 ... a1N")
    print("a21 a22 ... a2N")
    print("...")
    print("aN1 aN2 ... aNN")
    print("\nГде:")
    print("N - количество вершин (1-100)")
    print("S - начальная вершина (1-N)")
    print("aij - элементы матрицы смежности (0 или 1)")
    print("\nВведите данные:")

    find_connected_component()

    # Запуск тестов по желанию пользователя
    test_choice = input("\nЗапустить тесты? (y/n): ").lower()
    if test_choice == 'y':
        test_connected_component()


if __name__ == "__main__":
    main()
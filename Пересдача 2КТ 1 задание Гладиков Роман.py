#Гладиков Роман ИТ-5

import heapq
from collections import Counter


class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(text):
    if not text:
        return None, {}

    # Подсчет частот символов
    frequency = Counter(text)

    # Создание узлов для каждого символа
    heap = [Node(char, freq) for char, freq in frequency.items()]
    heapq.heapify(heap)

    # Построение дерева Хаффмана
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    # Генерация кодов
    codes = {}

    def generate_codes(node, current_code):
        if node is None:
            return

        if node.char is not None:
            codes[node.char] = current_code
            return

        generate_codes(node.left, current_code + "0")
        generate_codes(node.right, current_code + "1")

    root = heap[0] if heap else None
    if root:
        generate_codes(root, "")

    return root, codes


def print_codes(codes):
    print("Коды Хаффмана для каждой буквы:")
    for char, code in sorted(codes.items(), key=lambda x: len(x[1])):
        if char == ' ':
            print(f"Пробел: {code}")
        else:
            print(f"'{char}': {code}")


def print_tree(node, prefix="", is_left=True):
    if node is None:
        return

    if node.char is not None:
        char_display = f"'{node.char}'" if node.char != ' ' else "'ПРОБЕЛ'"
        print(prefix + ("└── " if is_left else "┌── ") + f"{char_display} (freq: {node.freq})")
    else:
        print(prefix + ("└── " if is_left else "┌── ") + f"Node (freq: {node.freq})")

    if node.left is not None:
        print_tree(node.left, prefix + ("    " if is_left else "│   "), True)
    if node.right is not None:
        print_tree(node.right, prefix + ("    " if is_left else "│   "), False)


def main():
    print("=== Построение дерева Хаффмана ===")

    text = input("Введите фразу на русском языке: ").strip()

    if not text:
        print("Ошибка: фраза не может быть пустой!")
        return

    root, codes = build_huffman_tree(text)

    if not codes:
        print("Не удалось построить дерево!")
        return

    print("\n" + "=" * 50)
    print_codes(codes)

    print("\n" + "=" * 50)
    print("Структура дерева Хаффмана:")
    print_tree(root)


# Тесты
def test_huffman():
    test_cases = [
        "привет мир",
        "а",
        "ааааа",
        "программирование"
    ]

    for test_text in test_cases:
        print(f"\nТест: '{test_text}'")
        root, codes = build_huffman_tree(test_text)
        print_codes(codes)
        print("---")


if __name__ == "__main__":
    main()

    # Запуск тестов
    test_choice = input("\nЗапустить тесты? (y/n): ").lower()
    if test_choice == 'y':
        test_huffman()
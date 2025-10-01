#Гладиков Роман ИТ-5
from collections import deque
import pickle

# Ввод данных
print("Введите элементы очереди через пробел:")
elements = input().split()

# Создаем очередь
queue = deque()
for elem in elements:
    queue.append(elem)

print(f"Очередь: {list(queue)}")

# Ввод K
K = int(input("Введите K: "))

# Проверка
if K > len(queue):
    print("Ошибка: K больше длины очереди")
    exit()

# Удаляем K элементов
print(f"Удаляем первые {K} элементов:")
removed = []
for i in range(K):
    elem = queue.popleft()
    removed.append(elem)
    print(elem)

# Сумма чисел (если элементы - числа)
total = 0
for elem in removed:
    try:
        total += float(elem)
    except:
        pass

print(f"Сумма: {total}")

# Новый первый элемент
if queue:
    new_first = queue[0]
    print(f"Новый первый элемент: {new_first}")
else:
    new_first = None
    print("Очередь пуста")

# Сохраняем в файл
result = {
    'удаленные': removed,
    'сумма': total,
    'новый_первый': new_first,
    'очередь_после': list(queue)
}

with open('rez.dat', 'wb') as f:
    pickle.dump(result, f)

print("Данные сохранены в rez.dat")

# Прямой и обратный обход
print("Прямой обход:")
for elem in queue:
    print(elem, end=" ")

print("Обратный обход:")
for elem in reversed(queue):
    print(elem, end=" ")
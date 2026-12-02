import random
from time import perf_counter

# Последовательный поиск в глубину (DFS)
def dfs_search(tree, x):
    n = len(tree)
    # Список найденных элементов
    result = []
    # Проверка на пустое дерево
    if n == 0:
        return result
    # Добавление корневого узла в стек
    stack = [0]
    # Обход дерева
    while stack:
        # Извлечение индекса текущего узла
        i = stack.pop()
        # Проверка значения узла
        if tree[i] == x:
            result.append(i)
        # Определение индексов потомков
        left = 2 * i + 1
        right = 2 * i + 2
        # Добавление правого потомка
        if right < n:
            stack.append(right)
        # Добавление левого потомка
        if left < n:
            stack.append(left)
    return result

def main():
    # Контрольный пример
    sample = [15, 8, 23, 19, 4, 19, 31]
    # Проверка корректности алгоритма
    assert sorted(dfs_search(sample, 19)) == [3, 5]
    assert dfs_search(sample, 100) == []
    assert dfs_search([], 19) == []
    assert dfs_search([19], 19) == [0]
    assert sorted(dfs_search([19] * 7, 19)) == list(range(7))
    print("Контрольные тесты пройдены.")
    print("Контрольный пример:",
          sorted(dfs_search(sample, 19)))
    # Ввод исходных данных
    n = int(input("Количество узлов дерева: "))
    if n < 0:
        raise ValueError(
            "Количество узлов не может быть отрицательным"
        )
    x = int(input("Искомое значение: "))
    # Инициализация генератора случайных чисел
    rng = random.Random(42)
    # Генерация элементов бинарного дерева
    tree = [rng.randint(0, 1000) for _ in range(n)]
    # Начало измерения времени
    start = perf_counter()
    # Выполнение последовательного поиска
    result = dfs_search(tree, x)
    # Завершение измерения времени
    elapsed = perf_counter() - start
    # Независимая проверка корректности
    expected = [
        i for i, value in enumerate(tree)
        if value == x
    ]
    correct = sorted(result) == expected
    # Вывод результатов
    print(f"Количество узлов: {n}")
    print(f"Искомое значение: {x}")
    print(f"Количество совпадений: {len(result)}")
    print(f"Первые 10 индексов в порядке DFS: {result[:10]}")
    print(f"Время поиска: {elapsed:.6f} с")
    print("Корректность:",
          "подтверждена" if correct else "ошибка")

if __name__ == "__main__":
    main()

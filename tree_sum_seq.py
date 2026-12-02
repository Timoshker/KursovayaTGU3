import random
from time import perf_counter


# Последовательное суммирование элементов дерева (DFS)
def dfs_sum(tree, root=0):
    n = len(tree)
    total = 0
    stack = [root] if 0 <= root < n else []

    while stack:
        # Извлечение индекса текущего узла
        i = stack.pop()

        # Прибавление значения узла к общей сумме
        total += tree[i]

        # Определение индексов потомков
        left = 2 * i + 1
        right = 2 * i + 2

        # Добавление правого потомка
        if right < n:
            stack.append(right)

        # Добавление левого потомка
        if left < n:
            stack.append(left)

    return total


def main():
    # Контрольный пример
    sample = [15, 8, 23, 19, 4, 19, 31]

    # Проверка корректности алгоритма
    assert dfs_sum(sample) == 119
    assert dfs_sum([]) == 0
    assert dfs_sum([19]) == 19
    assert dfs_sum([0] * 7) == 0
    assert dfs_sum([-5, 2, -3]) == -6
    assert dfs_sum(sample, 1) == 31

    print('Контрольные тесты пройдены.')
    print(f'Контрольный пример: {dfs_sum(sample)}')

    # Ввод количества узлов
    n = int(input('Количество узлов дерева: '))
    if n < 0:
        raise ValueError('Количество узлов не может быть отрицательным')

    # Генерация исходного дерева
    rng = random.Random(42)
    tree = [rng.randint(0, 1000) for _ in range(n)]

    # Измерение времени выполнения алгоритма
    start = perf_counter()
    result = dfs_sum(tree)
    elapsed = perf_counter() - start

    # Независимая проверка результата
    expected = sum(tree)
    correct = result == expected

    print(f'Количество узлов: {n}')
    print(f'Сумма элементов дерева: {result}')
    print(f'Эталонная сумма: {expected}')
    print(f'Время вычисления: {elapsed:.6f} с')
    print('Корректность:', 'подтверждена' if correct else 'ошибка')


if __name__ == '__main__':
    main()

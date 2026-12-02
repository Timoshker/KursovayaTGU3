import random
from multiprocessing import Pool, freeze_support
from time import perf_counter
import numpy as np
from tree_sum_seq import dfs_sum


def split_tree(tree, p):
    if p < 1:
        raise ValueError('p must be positive')
    roots = [0] if len(tree) else []
    prefix = 0
    while len(roots) < p and roots:
        i = roots[0]
        if 2*i+1 >= len(tree):
            break
        roots.pop(0)
        prefix += tree[i]
        roots.extend(j for j in (2*i+1, 2*i+2) if j < len(tree))
    return prefix, roots


_worker_tree = None


def init_worker(tree):
    global _worker_tree
    _worker_tree = tree


def sum_subtree(root):
    return dfs_sum(_worker_tree, root)


def parallel_sum(tree, p=4):
    prefix, roots = split_tree(tree, p)
    if not roots:
        return prefix
    with Pool(min(p, len(roots)), initializer=init_worker,
              initargs=(tree,)) as pool:
        parts = pool.map(sum_subtree, roots)
    return prefix + sum(parts)


def numpy_sum(tree):
    a = np.asarray(tree, dtype=np.int64)
    return int(np.sum(a, dtype=np.int64))


def timed(fn, *args):
    start = perf_counter()
    result = fn(*args)
    return result, perf_counter() - start


def main():
    for tree in ([], [19], [0]*7, [-5,2,-3], [15,8,23,19,4,19,31], [1,2]):
        expected = sum(tree)
        assert dfs_sum(tree) == expected
        assert numpy_sum(tree) == expected
        for p in (1, 2, 4, 8):
            assert parallel_sum(tree, p) == expected
    print('Control tests passed')
    for n in (100_000, 500_000, 1_000_000):
        rng = random.Random(42)
        tree = [rng.randint(0, 1000) for _ in range(n)]
        expected = sum(tree)
        print(f'n={n}, sum={expected}')
        for name, fn, args in [('DFS', dfs_sum, (tree,)),
                               ('multiprocessing', parallel_sum, (tree, 4)),
                               ('NumPy', numpy_sum, (tree,))]:
            result, t = timed(fn, *args)
            assert result == expected
            print(f'{name}: {t:.6f} s; sum={result}; correct=True')


if __name__ == '__main__':
    freeze_support()
    main()

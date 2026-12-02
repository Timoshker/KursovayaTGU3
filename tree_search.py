import random
from multiprocessing import Pool, freeze_support
from time import perf_counter
import numpy as np


def dfs_search(tree, x, root=0):
    n = len(tree)
    result = []
    stack = [root] if 0 <= root < n else []
    while stack:
        i = stack.pop()
        if tree[i] == x:
            result.append(i)
        left, right = 2*i+1, 2*i+2
        if right < n:
            stack.append(right)
        if left < n:
            stack.append(left)
    return result


def split_tree(tree, x, p):
    if p < 1:
        raise ValueError('p должно быть положительным')
    roots = [0] if len(tree) else []
    prefix = []
    while len(roots) < p and roots:
        i = roots[0]
        if 2*i+1 >= len(tree):
            break
        roots.pop(0)
        if tree[i] == x:
            prefix.append(i)
        roots.extend(j for j in (2*i+1, 2*i+2) if j < len(tree))
    return prefix, roots


_worker_tree = None
_worker_x = None


def init_worker(tree, x):
    global _worker_tree, _worker_x
    _worker_tree, _worker_x = tree, x


def search_subtree(root):
    return dfs_search(_worker_tree, _worker_x, root)


def parallel_search(tree, x, p=4):
    result, roots = split_tree(tree, x, p)
    if not roots:
        return result
    with Pool(min(p, len(roots)), initializer=init_worker,
              initargs=(tree, x)) as pool:
        parts = pool.map(search_subtree, roots)
    for part in parts:
        result.extend(part)
    return result


def numpy_search(tree, x):
    a = np.asarray(tree, dtype=np.int64)
    return np.flatnonzero(a == x).tolist()


def timed(fn, *args):
    start = perf_counter()
    result = fn(*args)
    return result, perf_counter()-start


def main():
    for tree, x in [([],19), ([19],19), ([1],19), ([19]*7,19),
                    ([15,8,23,19,4,19,31],19), ([1,2],2)]:
        expected = [i for i,v in enumerate(tree) if v == x]
        for p in (1, 3, 4):
            assert sorted(parallel_search(tree,x,p)) == expected
        assert sorted(dfs_search(tree,x)) == expected
        assert numpy_search(tree,x) == expected
    print('Контрольные испытания')
    for n in (100_000, 500_000, 1_000_000):
        rng = random.Random(42)
        tree = [rng.randint(0,1000) for _ in range(n)]
        expected = [i for i,v in enumerate(tree) if v == 19]
        print(f'n={n}, совпадения={len(expected)}')
        for name, fn, args in [('DFS',dfs_search,(tree,19)),
                               ('multiprocessing',parallel_search,(tree,19,4)),
                               ('NumPy',numpy_search,(tree,19))]:
            result,t = timed(fn,*args)
            assert sorted(result)==expected
            print(f'{name}: {t:.6f} s; Корректно=Да')


if __name__ == '__main__':
    freeze_support()
    main()

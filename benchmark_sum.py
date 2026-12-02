import csv
import multiprocessing as mp
import os
import platform
import random
from statistics import median
from time import perf_counter
from pathlib import Path
import numpy as np
from tree_sum import dfs_sum, parallel_sum, numpy_sum


def main():
    print('OS:', platform.platform())
    print('Python:', platform.python_version())
    print('NumPy:', np.__version__)
    print('Logical CPUs:', os.cpu_count())
    print('Start method:', mp.get_start_method())
    rows = []
    for n in (100_000, 500_000, 1_000_000):
        rng = random.Random(42)
        tree = [rng.randint(0, 1000) for _ in range(n)]
        expected = sum(tree)
        cases = [('DFS', dfs_sum, (tree,)),
                 *[(f'MP{p}', parallel_sum, (tree, p)) for p in (2, 4, 8)],
                 ('NumPy', numpy_sum, (tree,))]
        baseline = None
        for name, fn, args in cases:
            assert fn(*args) == expected
            times = []
            for _ in range(5):
                start = perf_counter()
                result = fn(*args)
                elapsed = perf_counter() - start
                assert result == expected
                times.append(elapsed)
            t = median(times)
            if baseline is None:
                baseline = t
            speedup = baseline / t
            efficiency = speedup / int(name[2:]) * 100 if name.startswith('MP') else None
            rows.append([n, name, expected, *times, t, speedup, efficiency])
            print(f'n={n}, {name}: sum={expected}, median={t:.6f} s, R={speedup:.3f}, E={efficiency:.2f}%' if efficiency is not None else f'n={n}, {name}: sum={expected}, median={t:.6f} s, R={speedup:.3f}', flush=True)
    path = Path(__file__).with_name('sum_benchmark.csv')
    with path.open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['n', 'algorithm', 'sum', 't1', 't2', 't3', 't4', 't5', 'median', 'speedup', 'efficiency_percent'])
        writer.writerows(rows)
    print('Saved:', path)


if __name__ == '__main__':
    mp.freeze_support()
    main()

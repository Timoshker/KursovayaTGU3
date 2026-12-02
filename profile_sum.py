import cProfile
import multiprocessing as mp
import pstats
import random
from pathlib import Path
from tree_sum import dfs_sum, parallel_sum, numpy_sum


def main():
    rng = random.Random(42)
    tree = [rng.randint(0, 1000) for _ in range(1_000_000)]
    expected = sum(tree)
    path = Path(__file__).with_name('sum_profile_log.txt')
    with path.open('w', encoding='utf-8') as f:
        for name, fn, args in [('DFS', dfs_sum, (tree,)), ('MP4', parallel_sum, (tree, 4)), ('NumPy', numpy_sum, (tree,))]:
            profiler = cProfile.Profile()
            result = profiler.runcall(fn, *args)
            assert result == expected
            print(f'\n{name}: sum={result}', file=f)
            pstats.Stats(profiler, stream=f).strip_dirs().sort_stats('cumulative').print_stats(15)
    print(path.read_text(encoding='utf-8'))


if __name__ == '__main__':
    mp.freeze_support()
    main()

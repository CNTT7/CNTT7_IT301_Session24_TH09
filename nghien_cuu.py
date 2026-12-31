import cProfile
import pstats

from xep_hang_tai_xe import fast_ranks, slow_ranks


def main():
    counts = [(k * 7919) % 2001 for k in range(3000)]

    for name, function in (("bản cũ", slow_ranks), ("bản mới", fast_ranks)):
        profiler = cProfile.Profile()
        profiler.enable()
        function(counts)
        profiler.disable()

        print("=== %s ===" % name)
        stats = pstats.Stats(profiler)
        stats.sort_stats("cumulative").print_stats(5)


if __name__ == "__main__":
    main()

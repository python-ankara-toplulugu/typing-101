import timeit
from primes_cython import primes as primes_cython
from primes_mypyc import primes as primes_mypyc
from primes import primes


def bench_cython():
    for _ in range(1_000_000):
        primes_cython(10)


def bench_python():
    for _ in range(1_000_000):
        primes(10)


def bench_mypyc():
    for _ in range(1_000_000):
        primes_mypyc(10)


if __name__ == "__main__":
    duration = timeit.timeit(bench_python, number=1)
    print(f"Python: Executed 1,000,000 times in {duration:.4f} seconds")

    duration = timeit.timeit(bench_mypyc, number=1)
    print(f"MyPyC: Executed 1,000,000 times in {duration:.4f} seconds")

    duration = timeit.timeit(bench_cython, number=1)
    print(f"Cython: Executed 1,000,000 times in {duration:.4f} seconds")

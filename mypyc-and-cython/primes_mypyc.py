def primes(nb_primes: int) -> list[int]:
    if nb_primes > 1000:
        nb_primes = 1000

    p: list[int] = []
    n: int = 2

    while len(p) < nb_primes:
        for prime in p:
            if n % prime == 0:
                break
        else:
            p.append(n)
        n += 1

    return p

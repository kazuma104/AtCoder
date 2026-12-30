import sys

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]


def search(N, special, limit):  # special 番目の素数の指数は limit 以下
    best = 0
    number = 1
    stack = [(1, 1, 0, 60)]  # n、約数の個数、次の素数、指数の上限
    while stack:
        n, count, k, top = stack.pop()
        if count > best:
            best, number = count, n
        if k == len(PRIMES):
            continue
        p = PRIMES[k]
        if k == special:
            for e in range(min(top, limit) + 1):
                if n > N:
                    break
                stack.append((n, count * (e + 1), k + 1, top if e == limit else e))
                n *= p
        else:
            for e in range(1, top + 1):  # 指数 0 なら、後も全部 0
                n *= p
                if n > N:
                    break
                stack.append((n, count * (e + 1), k + 1, e))
    return best, number


def main():
    data = list(map(int, sys.stdin.read().split()))
    for i in range(1, len(data), 2):
        N, D = data[i], data[i + 1]
        best = (0, 0)
        for k, p in enumerate(PRIMES):
            e = 0
            while D % p == 0:
                D //= p
                e += 1
            if e:
                best = max(best, search(N, k, e - 1))
        if D > 1:
            best = max(best, search(N, -1, 0))
        print(best[1])


main()

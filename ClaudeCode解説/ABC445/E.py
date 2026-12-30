import sys
import numpy as np


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    T = data[0]
    top = max(data[1:]) + 1
    small = np.zeros(top, dtype=np.int32)  # 一番小さい素因数（素数は 0）
    for p in range(2, int(top**0.5) + 1):
        if small[p] == 0:
            part = small[p * p::p]
            part[part == 0] = p
    q = 1
    for _ in range(T):
        N = data[q]
        A = data[q + 1:q + 1 + N]
        q += 1 + N
        first = {}  # 素数 -> (1 番目の指数, だれのものか, 2 番目の指数)
        for k, a in enumerate(A):
            while a > 1:
                p = int(small[a]) or a
                e = 0
                while a % p == 0:
                    a //= p
                    e += 1
                if p not in first:
                    first[p] = (e, k, 0)
                else:
                    e1, who, e2 = first[p]
                    if e > e1:
                        first[p] = (e, k, e1)
                    elif e > e2:
                        first[p] = (e1, who, e)
        lcm = 1
        cut = [1] * N
        for p, (e1, who, e2) in first.items():
            lcm = lcm * p**e1 % MOD
            if e1 > e2:
                cut[who] = cut[who] * p ** (e1 - e2) % MOD
        print(*[lcm if c == 1 else lcm * pow(c, -1, MOD) % MOD for c in cut])


main()

import numpy as np


def main():
    N, L, R = map(int, input().split())
    basis = []
    for a in map(int, input().split()):
        for b in basis:
            if a ^ b < a:  # b の一番上のビットを消せる
                a ^= b
        if a:
            basis.append(a)
    # 一番上のビットが、ほかの基底では 0 になるように整える
    basis.sort()
    for i in range(len(basis)):
        top = 1 << (basis[i].bit_length() - 1)
        for j in range(len(basis)):
            if j != i and basis[j] & top:
                basis[j] ^= basis[i]
    x = np.arange(L - 1, R, dtype=np.int64)
    ans = np.zeros(len(x), dtype=np.int64)
    for i, b in enumerate(basis):
        ans ^= np.where((x >> i) & 1 == 1, b, 0)
    print(*ans.tolist())


main()

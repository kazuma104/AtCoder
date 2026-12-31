import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N, M = int(data[0]), int(data[1])
    S = np.frombuffer(b"".join(data[2:]), dtype=np.uint8).reshape(N, M).astype(np.int64) - 97
    parts = [S[:, i] * 26**i for i in range(M)]
    whole = sum(parts)

    def pairs(code):  # 同じ値の組の個数
        code = np.sort(code)
        ends = np.flatnonzero(np.append(code[1:] != code[:-1], True))
        size = np.diff(np.append(-1, ends))
        return int((size * (size - 1) // 2).sum())

    c0 = pairs(whole)
    c1 = sum(pairs(whole - p) for p in parts) - M * c0
    c2 = sum(pairs(whole - parts[i] - parts[j]) for i in range(M) for j in range(i))
    c2 -= (M - 1) * c1 + M * (M - 1) // 2 * c0
    print(c0 + c1 + c2)


main()

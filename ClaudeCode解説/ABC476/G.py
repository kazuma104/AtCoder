import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    C = [[0] * 130 for _ in range(61)]
    for n in range(61):
        C[n][0] = 1
        for r in range(1, n + 1):
            C[n][r] = C[n - 1][r - 1] + C[n - 1][r]
    out = []
    for i in range(1, len(data), 2):
        x, end = data[i], data[i + 1] + 1
        best = [0] * 61
        while x < end:
            k = (x & -x).bit_length() - 1  # x から始められる一番大きいブロック
            while x + (1 << k) > end:
                k -= 1
            c = bin(x).count("1")
            row = C[k]
            m = 0
            for v in range(60, c - 1, -1):
                if best[v] > m:
                    m = best[v]
                best[v] = m + row[v - c]
            x += 1 << k
        out.append(max(best))
    print("\n".join(map(str, out)))


main()

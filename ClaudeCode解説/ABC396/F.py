def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    bit = [0] * (M + 1)
    inversions = 0
    for i, a in enumerate(A):
        small = 0  # 左にある、a 以下の個数
        p = a + 1
        while p:
            small += bit[p]
            p &= p - 1
        inversions += i - small
        p = a + 1
        while p <= M:
            bit[p] += 1
            p += p & -p
    places = [[] for _ in range(M)]
    for i, a in enumerate(A):
        places[a].append(i)
    out = []
    for k in range(M):
        out.append(inversions)
        line = places[M - 1 - k]
        c = len(line)
        for t, p in enumerate(line):
            inversions += (p - t) - ((N - 1 - p) - (c - 1 - t))
    print("\n".join(map(str, out)))


main()

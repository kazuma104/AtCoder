def main():
    N = int(input())
    D = [[0] * N for _ in range(N)]
    for i in range(N - 1):
        for j, d in enumerate(map(int, input().split()), i + 1):
            D[i][j] = d
    full = (1 << N) - 1
    best = [0] * (1 << N)
    for used in range(full - 1, -1, -1):
        i = 0
        while used >> i & 1:
            i += 1
        with_i = used | 1 << i
        top = best[with_i]  # i を使わない
        for j in range(i + 1, N):
            if not used >> j & 1:
                x = D[i][j] + best[with_i | 1 << j]
                if x > top:
                    top = x
        best[used] = top
    print(best[0])


main()

def main():
    N, T, M, K = map(int, input().split())
    f = [1.0] + [0.0] * K
    limit = min(N, M)
    for _ in range(T):
        new = [1.0]
        for k in range(1, K + 1):
            base = f[k]
            gain = [f[max(0, k - m)] - base for m in range(M + 1)]
            # best[j] = r 個のボタンに、合計 j 回分けたときの最大
            best = [0.0] * (M + 1)
            top = 0.0
            for r in range(limit):
                after = [0.0] * (M + 1)
                for j in range(1, M + 1):
                    x = best[j]
                    for m in range(1, j + 1):
                        y = best[j - m] + gain[m]
                        if y > x:
                            x = y
                    after[j] = x
                if after == best:
                    break
                best = after
            new.append(base + best[M] / N)
        f = new
    print(f[K])


main()

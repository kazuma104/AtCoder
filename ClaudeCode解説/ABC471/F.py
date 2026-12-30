N, K = map(int, input().split())
S = [input().strip() for _ in range(N)]
S.sort(key=lambda s: (len(s), s), reverse=True)
best = max(S[K - 1:], key=int)  # 数として一番大きいもの


def number(chosen):  # つなげた数の最大（桁数, 文字列）
    chosen = sorted(chosen, key=lambda s: (s * 20)[:20], reverse=True)
    x = "".join(chosen).lstrip("0")
    return len(x), x


ans = max(number(S[:K]), number(S[:K - 1] + [best]))[1]
print(ans or 0)

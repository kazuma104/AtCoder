import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    C = data[2::2]
    V = data[3::2]
    NONE = -(1 << 60)
    # 残した個数 r ごとの、1 番よい値、その色、違う色での 2 番目
    best = [NONE] * (N + 2)
    color = [-1] * (N + 2)
    second = [NONE] * (N + 2)
    best[0] = 0  # まだ 1 つも残していない
    for i in range(N):
        # i 個のボールを見たところ。残した個数は i-K 〜 i
        c, v = C[i], V[i]
        for r in range(i, max(0, i - K) - 1, -1):  # 大きい方から
            x = (second[r] if color[r] == c else best[r]) + v
            s = r + 1
            if x > best[s]:
                if color[s] != c:
                    second[s] = best[s]
                    color[s] = c
                best[s] = x
            elif color[s] != c and x > second[s]:
                second[s] = x
    # 残したのは N-K 個
    print(best[N - K] if best[N - K] >= 0 else -1)


main()

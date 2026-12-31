import sys


def main():
    INF = 1 << 30
    data = sys.stdin.read().split()
    out = []
    for q in range(1, len(data), 2):
        S, K = data[q], int(data[q + 1])
        n = len(S)
        w = K + 4  # d + 1 を 0 〜 K + 2 で持つ（1 つ余裕を取る）
        # dp[4 つの r を並べた、長さ 4 w の列]
        start = [INF] * (4 * w)
        start[3 * w + 1] = 0  # 最初は「3 文字以上残した」と同じ
        line = [start, [INF] * (4 * w), [INF] * (4 * w), [INF] * (4 * w)]
        end = [0] * (n + 3)  # もとの ABC がここで終わるか
        i = S.find("ABC")
        while i >= 0:
            end[i + 2] = 1
            i = S.find("ABC", i + 1)
        for i in range(n):
            now, nxt, far = line[0], line[1], line[3]
            e = end[i]
            # 1 文字を残す
            for r in range(4):
                s = r + 1 if r < 3 else 3
                lose = e if s < 3 else 0
                p, t = r * w, s * w - lose
                for d in range(lose, w):
                    x = now[p + d]
                    if x < nxt[t + d]:
                        nxt[t + d] = x
            # 3 文字を ABC にする
            if i + 2 < n:
                cost = (S[i] != "A") + (S[i + 1] != "B") + (S[i + 2] != "C")
                up = 1 - e - end[i + 1] - end[i + 2]
                for d in range(w - 1):
                    x = now[d]
                    for y in (now[w + d], now[2 * w + d], now[3 * w + d]):
                        if y < x:
                            x = y
                    if x + cost < far[d + up]:
                        far[d + up] = x + cost
            for d in range(4 * w):
                now[d] = INF
            line = [line[1], line[2], line[3], now]
        ans = min(line[0][K + 1::w])
        out.append(ans if ans < INF else -1)
    print("\n".join(map(str, out)))


main()

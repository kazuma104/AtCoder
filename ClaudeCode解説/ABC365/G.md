# ABC365 G - AtCoder Office

[問題ページ](https://atcoder.jp/contests/abc365/tasks/abc365_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：記録の多い人は1回で全員分、少ない人は直接くらべる**

## 問題の要約

M 回の入退室の記録があります。「A さんと B さんが両方オフィスにいた時間」を Q 回答えてください。

- N, M, Q ≤ 2×10^5

## 考え方

**記録の多い人と少ない人で、方法を変えます**（平方分割）。

### 記録の多い人（300 回以上）

多くても `2×10^5 ÷ 300` ≒ 670 人しかいません。

その人 h について、記録を時刻順に1回だけ見ながら、「今までに h がいた時間 c」を計算します。ほかの人 p が入ったときに c を引き、出たときに c を足せば、最後には、p がいた間に h もいた時間になります。**1回で全員分**が分かります。

### どちらも少ない人

2人の記録を、時刻順に並べながら直接くらべます（600 回以下）。

同じ質問が何度も来るかもしれないので、質問の組をまとめて、1回だけ計算します。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 8
10 1
20 2
30 1
40 3
50 2
60 3
70 1
80 1
3
1 2
2 3
1 3
```

出力
```text
10
10
0
```

1 と 2 は 20〜30、2 と 3 は 40〜50 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    T = data[2:2 + 2 * M:2]
    P = data[3:3 + 2 * M:2]
    times = [[] for _ in range(N + 1)]
    sign = []  # 入ったら -1、出たら +1
    for t, p in zip(T, P):
        sign.append(1 if len(times[p]) % 2 else -1)
        times[p].append(t)
    Q = data[2 + 2 * M]
    A = data[3 + 2 * M::2]
    B = data[4 + 2 * M::2]
    groups = [{} for _ in range(N + 1)]  # 記録の多い方の人ごとに、相手 -> 時間
    for i in range(Q):
        a, b = A[i], B[i]
        if len(times[a]) < len(times[b]):
            A[i], B[i] = a, b = b, a
        groups[a][b] = 0
    for h in range(1, N + 1):
        if not groups[h]:
            continue
        group = groups[h]
        X = times[h]
        if len(X) >= 300:
            result = [0] * (N + 1)
            c = 0
            inside = False
            last = 0
            for i in range(M):
                t = T[i]
                if inside:
                    c += t - last
                last = t
                p = P[i]
                result[p] += sign[i] * c
                if p == h:
                    inside = not inside
            for p in group:
                group[p] = result[p]
        else:
            n = len(X)
            for p in group:
                Y = times[p]
                m = len(Y)
                i = j = 0
                total = 0
                while i < n and j < m:
                    l = X[i] if X[i] > Y[j] else Y[j]
                    a, b = X[i + 1], Y[j + 1]
                    if a < b:
                        if a > l:
                            total += a - l
                        i += 2
                    else:
                        if b > l:
                            total += b - l
                        j += 2
                group[p] = total
    print("\n".join(str(groups[A[i]][B[i]]) for i in range(Q)))


main()
```

計算量：O((M + Q) √M)

## 間違えやすいところ

- 直接くらべるだけだと、記録がとても多い人への質問が続いたときに、間に合いません。

## 覚えておきたいこと

合計の大きさが決まっているときは、**大きいものは少ししかない**ことを使って、方法を分ける。

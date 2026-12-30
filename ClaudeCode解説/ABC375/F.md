# ABC375 F - Road Blocked

[問題ページ](https://atcoder.jp/contests/abc375/tasks/abc375_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆から見て、道路を加えていく**

## 問題の要約

N 個の都市と M 本の道路があります。「道路 i を通行止めにする」（300 回以下）と「x から y への最短距離を答える」を Q 回行ってください。

- N ≤ 300、Q ≤ 2×10^5

## 考え方

道路が減ると、最短距離を直すのは大変です。でも、道路が**増える**のなら簡単です。そこで、質問を**逆の順番**に見ます。

1. 最後まで通行止めにならない道路だけで、全部の組の最短距離を求める（**ワーシャル・フロイド法**、300³ = 2700万）
2. 後ろから見て、通行止めの質問が来たら、その道路 (a, b, c) を加える。新しい最短距離は、その道路を使う場合とくらべて、

```
D[x][y] = min( D[x][y], D[x][a] + c + D[b][y], D[x][b] + c + D[a][y] )
```

3. 距離の質問は、表を見るだけ

2 は1回 N² = 9万の計算で、300 回以下です。numpy を使います。

## 小さい例で確認

入力
```text
3 3 4
1 2 5
1 3 10
2 3 6
2 1 3
1 2
2 1 3
2 1 2
```

出力
```text
10
11
5
```

1−3 の道路が止まると、2 を通って 11 です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    roads = [(data[i] - 1, data[i + 1] - 1, data[i + 2]) for i in range(3, 3 + 3 * M, 3)]
    p = 3 + 3 * M
    queries = []
    closed = [False] * M
    for _ in range(Q):
        if data[p] == 1:
            queries.append((data[p + 1] - 1, -1))
            closed[data[p + 1] - 1] = True
            p += 2
        else:
            queries.append((data[p + 1] - 1, data[p + 2] - 1))
            p += 3
    INF = 1 << 50
    D = np.full((N, N), INF, dtype=np.int64)
    D[np.arange(N), np.arange(N)] = 0
    for i, (a, b, c) in enumerate(roads):
        if not closed[i]:
            D[a, b] = D[b, a] = c
    for k in range(N):
        np.minimum(D, D[:, k:k + 1] + D[k:k + 1], out=D)
    out = []
    for x, y in reversed(queries):
        if y < 0:
            a, b, c = roads[x]
            one = D[:, a:a + 1] + (D[b:b + 1] + c)
            two = D[:, b:b + 1] + (D[a:a + 1] + c)
            np.minimum(D, one, out=D)
            np.minimum(D, two, out=D)
        else:
            d = D.item(x, y)
            out.append(d if d < INF else -1)
    print("\n".join(map(str, reversed(out))))


main()
```

計算量：O(N³ + 300 N² + Q)

## 間違えやすいところ

- 答えは逆の順番に出てくるので、最後にひっくり返します。

## 覚えておきたいこと

「消していく」質問は、**逆から見て「加えていく」**に変える。

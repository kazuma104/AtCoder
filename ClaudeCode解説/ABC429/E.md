# ABC429 E - Hit and Away

[問題ページ](https://atcoder.jp/contests/abc429/tasks/abc429_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：近い安全な頂点を、2つまで覚える幅優先探索**

## 問題の要約

グラフの頂点は、安全か危険です。危険な頂点 v ごとに、「ある安全な頂点から出発し、v を通って、別の安全な頂点へ行く」ときの、最短の時間を求めてください。

- N, M ≤ 2×10^5

## 考え方

答えは、「v に一番近い安全な頂点までの距離」と「2番目に近い、**別の**安全な頂点までの距離」の和です。

全部の安全な頂点を同時に出発点にして、**幅優先探索**をします。普通は、1つの頂点を1回しか見ませんが、ここでは、「**違う出発点から来たなら、2回まで**」見るようにします。

頂点ごとに、来た出発点を2つまで覚えます。

- 同じ出発点から2回目に来たときは、無視する
- もう2つ覚えていたら、無視する

3番目以後の出発点は、広げても、どの頂点の2番以内にも入らないので、捨ててよいです。全体で、普通の幅優先探索の2倍の手間です。

## 小さい例で確認

入力
```text
5 5
1 2
2 3
3 4
4 5
1 5
SDDDS
```

出力
```text
3
4
3
```

頂点 2 は、1 まで 1、（1 を通って）5 まで 2 なので 3 です。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, M = int(data[0]), int(data[1])
    graph = [[] for _ in range(N)]
    for i in range(2, 2 + 2 * M, 2):
        u, v = int(data[i]) - 1, int(data[i + 1]) - 1
        graph[u].append(v)
        graph[v].append(u)
    S = data[2 + 2 * M]
    first = [-1] * N  # 最初に来た出発点
    second = [-1] * N
    total = [0] * N  # 2 つの距離の合計
    now = []
    for v in range(N):
        if S[v] == 83:  # "S"
            first[v] = v
            now.append((v, v))
    d = 0
    while now:
        d += 1
        after = []
        for v, s in now:
            for u in graph[v]:
                if first[u] < 0:
                    first[u] = s
                elif second[u] < 0 and first[u] != s:
                    second[u] = s
                else:
                    continue
                total[u] += d
                after.append((u, s))
        now = after
    print("\n".join([str(total[v]) for v in range(N) if S[v] == 68]))


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 同じ安全な頂点を、2番目として数えてはいけません。

## 覚えておきたいこと

「近い方から2つ」は、**違う出発点を2つまで覚える**、同時出発の幅優先探索。

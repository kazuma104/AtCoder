# ABC451 F - Make Bipartite 3

[問題ページ](https://atcoder.jp/contests/abc451/tasks/abc451_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色を持つ Union-Find で、少ない方を足す**

## 問題の要約

辺のないグラフに、辺を1本ずつ加えます。毎回、「どの辺の両はしも違う色」になるように白黒で塗れるかを判定し、塗れるなら、黒の頂点の最小の個数を答えてください。

- N, Q ≤ 2×10^5

## 考え方

連結成分ごとに、塗り方は2通り（白黒を入れかえたもの）だけです。だから、2つの色の頂点の個数のうち、**少ない方**を黒にすればよく、答えは成分ごとの `min(色 0, 色 1)` の合計です。

**Union-Find** に、「親と違う色かどうか」を持たせます。根までたどると、自分の色が分かります。

辺 (u, v) を加えるとき、

- 同じ成分で、色が違う：何も変わらない
- 同じ成分で、色が同じ：もう塗れない。この後もずっと −1
- 違う成分：小さい方を大きい方につなぐ。u と v の色が違うように、つなぐ根の色を決め、個数を足す

## 小さい例で確認

入力
```text
4 5
1 2
2 3
1 3
3 4
1 4
```

出力
```text
1
1
-1
-1
-1
```

3 本目で、長さ 3 の輪ができます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 1))
    differ = [0] * (N + 1)  # 親と色が違えば 1
    count = [[1, 0] for _ in range(N + 1)]  # 根と同じ色、違う色の個数
    ans = 0
    out = []
    for i in range(2, 2 + 2 * Q, 2):
        u, v = data[i], data[i + 1]
        c = 1  # つなぐ 2 つの根の色が違えば 1
        while parent[u] != u:
            c ^= differ[u]
            u = parent[u]
        while parent[v] != v:
            c ^= differ[v]
            v = parent[v]
        if u == v:
            if c == 1:  # 同じ色の 2 頂点をつないでしまった
                out += [-1] * (Q - len(out))
                break
        else:
            if sum(count[u]) < sum(count[v]):
                u, v = v, u
            a, b = count[u], count[v]
            ans -= min(a) + min(b)
            parent[v] = u
            differ[v] = c
            a[0] += b[c]
            a[1] += b[1 - c]
            ans += min(a)
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 一度塗れなくなったら、辺が増えるだけなので、もう塗れるようにはなりません。

## 覚えておきたいこと

2色に塗る問題を辺の追加で行うときは、**親との色の違いを持つ Union-Find**。

# ABC328 E - Modulo MST

[問題ページ](https://atcoder.jp/contests/abc328/tasks/abc328_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全域木を全部試す**

## 問題の要約

N 頂点 M 辺のグラフで、辺の重みの合計を K で割った余りが最小になる全域木を求め、その余りを答えてください。

- N ≤ 8

## 考え方

余りの最小なので、「軽い辺から選ぶ」方法は使えません。

辺は多くても 28 本で、全域木は N − 1 = 7 本の辺を選んで作ります。`C(28, 7)` = 約118万通りなので、**全部試せます**。

深さ優先探索で、辺を順に「使う・使わない」と決めていきます。使うときは、両端が違うかたまりにあることを確かめ（同じなら輪ができる）、2つのかたまりを1つにします。かたまりの番号のリストを毎回作り直せば、もどるのも簡単です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 4 10
1 2 3
2 3 4
3 4 5
1 4 6
```

出力
```text
2
```

3 + 4 + 5 = 12 で、余りは 2 です。

## コード

```python
def main():
    N, M, K = map(int, input().split())
    edges = []
    for _ in range(M):
        u, v, w = map(int, input().split())
        edges.append((u - 1, v - 1, w))
    best = K

    def search(i, group, count, total):
        nonlocal best
        if count == N - 1:
            best = min(best, total % K)
            return
        if M - i < N - 1 - count:  # 辺が足りない
            return
        search(i + 1, group, count, total)
        u, v, w = edges[i]
        a, b = group[u], group[v]
        if a != b:
            search(i + 1, [a if g == b else g for g in group], count + 1, total + w)

    search(0, list(range(N)), 0, 0)
    print(best)


main()
```

計算量：O(C(M, N−1) × N)

## 間違えやすいところ

- 余りの最小は、普通の最小全域木の方法（クラスカル法）では求まりません。

## 覚えておきたいこと

N がとても小さければ、**辺の選び方を全部試す**。

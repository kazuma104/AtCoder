# ABC244 E - King Bombee

[問題ページ](https://atcoder.jp/contests/abc244/tasks/abc244_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：訪れた回数の偶奇も状態に**

## 問題の要約

グラフの上を、頂点 S から K 回動いて T に着きます。途中で頂点 X を通る回数が偶数の動き方は何通りですか（998244353 で割った余り）。

- N, M, K ≤ 2000

## 考え方

動いた回数を順に増やしていく DP に、「X を通った回数の**偶奇**」を加えます。

`dp[p][v]` = 今頂点 v にいて、X を通った回数の偶奇が p の動き方の数

1回動くごとに、全部の辺 (u, v) について、両方の向きに足します。X に着いたときは、偶奇を入れかえます。これは、1回分の計算が終わった後に `dp[0][X]` と `dp[1][X]` を**交換**するだけです。

計算は `K × M × 4` = 1600万回です。**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
4 4 4 1 3 2
1 2
2 3
3 4
1 4
```

出力
```text
4
```

1 から 3 へ4回で行く道のうち、2 を偶数回通るものです。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N, M, K, S, T, X = map(int, input().split())
    MOD = 998244353
    graph = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)
    even = [0] * (N + 1)
    odd = [0] * (N + 1)
    even[S] = 1
    for _ in range(K):
        new_even = [sum([even[u] for u in g]) % MOD for g in graph]
        new_odd = [sum([odd[u] for u in g]) % MOD for g in graph]
        # X に着いたら、偶奇が入れかわる
        new_even[X], new_odd[X] = new_odd[X], new_even[X]
        even, odd = new_even, new_odd
    print(even[T])


main()
```

計算量：O(K(N + M))

## 間違えやすいところ

- X を通った回数そのものを持つ必要はありません。

## 覚えておきたいこと

「偶数回」の条件は、**偶奇を状態に加える**。

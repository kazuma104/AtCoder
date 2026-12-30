# ABC372 F - Teleporting Takahashi 2

[問題ページ](https://atcoder.jp/contests/abc372/tasks/abc372_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全体を1つ回して、増える分だけ足す**

## 問題の要約

N 頂点の輪（i → i+1）に、M 本の辺を加えた有向グラフがあります。頂点 1 から、ちょうど K 回移動する方法は何通りですか（998244353 で割った余り）。

- N, K ≤ 2×10^5、M ≤ 50

## 考え方

`dp[v]` = 今、頂点 v にいる方法の数とします。1回の移動で、

```
新しい dp[v + 1] = dp[v] + （v + 1 に入る、加えた辺の分）
```

となります。前の項は、**全体を1つ回すだけ**です。

本当に配列を動かすと1回 O(N) かかるので、かわりに、「頂点 v の値は、配列の `v − t` 番目にある」（t は移動した回数）と、読む場所の方をずらします。すると、何もしなくても、1つ回ったことになります。

加えた辺 (x, y) の分だけ、`dp[x]` を読んで、新しい場所の `dp[y]` に足します。1回 O(M) なので、全部で O(KM) = 1000万回です。

読む値は、足す前のものを先に全部取り出しておきます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
6 2 5
1 4
2 5
```

出力
```text
5
```

公式の例と同じです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    MOD = 998244353
    X = [x - 1 for x in data[3::2]]
    Y = [y - 1 for y in data[4::2]]
    dp = [0] * N
    dp[0] = 1
    edges = range(M)
    values = [0] * M
    t = 0  # 頂点 v の値は、dp[(v - t) % N]
    for _ in range(K):
        for i in edges:
            values[i] = dp[X[i] - t]
        t += 1
        if t == N:
            t = 0
        for i in edges:
            p = Y[i] - t
            x = dp[p] + values[i]
            dp[p] = x - MOD if x >= MOD else x
    print(sum(dp) % MOD)


main()
```

計算量：O(N + KM)

## 間違えやすいところ

- `Y − t` がマイナスになっても、Python では後ろから数えるので、輪として正しく動きます。

## 覚えておきたいこと

「全体がずれる」だけの変化は、**配列を動かさずに、読む場所をずらす**。

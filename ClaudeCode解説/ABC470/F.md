# ABC470 F - Googol Swaps

[問題ページ](https://atcoder.jp/contests/abc470/tasks/abc470_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながった場所は自由。違いは偶数回かどうかだけ**

## 問題の要約

文字列 S に、「M 個の組 (A_i, B_i) から1つ選んで、その2文字を入れかえる」を、ちょうど 10^100 回行います。最後にあり得る文字列の個数を、998244353 で割った余りで求めてください。

- N, M ≤ 2×10^5

## 考え方

場所を頂点、組を辺とするグラフを考えます。つながった部分（**連結成分**）の中では、入れかえをくり返して、どんな並べ替えも作れます。

### 偶数回の条件

10^100 は偶数です。入れかえの回数の偶奇は、並べ替えごとに決まっています（偶置換と奇置換）。だから、作れるのは、全部の成分を合わせて**偶置換**になるものだけです。

- どこかの成分に、**同じ文字が 2 つ以上**あるとき：その2つを入れかえても文字列は変わらないので、偶奇を自由に直せる。どの並びも作れる
- どの成分でも、文字が全部違うとき：並びと置換が1対1なので、**ちょうど半分**だけ作れる

### 並びの個数

成分の大きさが c で、文字 a が n_a 個なら、`c! ÷ (n_a! n_b! …)` 通りです。全部の成分の積をとります。

## 小さい例で確認

入力
```text
3 2
abc
1 2
2 3
```

出力
```text
3
```

6 通りの半分で abc, bca, cab です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    MOD = 998244353
    N, M = int(data[0]), int(data[1])
    S = data[2]
    parent = list(range(N))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for i in range(3, 3 + 2 * M, 2):
        a, b = find(int(data[i]) - 1), find(int(data[i + 1]) - 1)
        if a != b:
            parent[a] = b
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    size = {}
    letters = {}
    for v in range(N):
        r = find(v)
        size[r] = size.get(r, 0) + 1
        letters[r, S[v]] = letters.get((r, S[v]), 0) + 1
    ans = 1
    for c in size.values():
        ans = ans * fact[c] % MOD
    down = 1
    for c in letters.values():
        down = down * fact[c] % MOD
    ans = ans * pow(down, -1, MOD) % MOD
    if max(letters.values()) == 1:
        ans = ans * pow(2, -1, MOD) % MOD
    print(ans)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 半分になるのは、全体で同じ文字の重なりが、どの**成分の中にも**ないときです。違う成分の同じ文字は関係ありません。

## 覚えておきたいこと

「入れかえを何回も」は、**連結成分ごとに自由**。回数が決まっているときは、偶奇だけを確かめる。

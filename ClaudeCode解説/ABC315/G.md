# ABC315 G - Ai + Bj + Ck = X (1 <= i, j, k <= N)

[問題ページ](https://atcoder.jp/contests/abc315/tasks/abc315_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：k を決めて、1次の不定方程式を解く**

## 問題の要約

`A i + B j + C k = X`、`1 ≤ i, j, k ≤ N` を満たす整数の組はいくつありますか。

- N ≤ 10^6、X ≤ 3×10^15

## 考え方

k を全部（100万通り）試します。すると、`A i + B j = R`（R = X − C k）の、範囲内の解の個数を、1つにつき O(1) で求めればよいです。

### 解の形

`g = gcd(A, B)` とします。R が g で割り切れなければ、解はありません。割り切れるなら、全体を g で割って、`a i + b j = r` とします（a と b の最大公約数は 1）。

b で割った余りを考えると、`a i ≡ r (mod b)` なので、`i ≡ r × a^(−1) (mod b)` と決まります。つまり、i は「ある余りから b おき」に並びます。

### 範囲

- `1 ≤ i ≤ N`
- `1 ≤ j ≤ N` から、`r − b N ≤ a i ≤ r − b`

この範囲 `[low, high]` の中で、余りが合う i の個数を数えます。

## 小さい例で確認

入力
```text
5 1 2 3 15
```

出力
```text
8
```

k = 1, 2, 3, 4 のとき、それぞれ 2, 3, 2, 1 個です。

## コード

```python
def main():
    from math import gcd

    N, A, B, C, X = map(int, input().split())
    g = gcd(A, B)
    a, b = A // g, B // g
    inverse = pow(a, -1, b)
    ans = 0
    R = X
    for _ in range(N):
        R -= C
        if R <= 0:
            break
        if R % g:
            continue
        r = R // g
        high = min(N, (r - b) // a)
        low = max(1, -((b * N - r) // a))  # (r - b * N) / a の切り上げ
        if low > high:
            continue
        first = r % b * inverse % b  # i を b で割った余り
        # low 〜 high の中で、余りが first のものの個数
        ans += (high - first) // b - (low - 1 - first) // b
    print(ans)


main()
```

計算量：O(N)

## 間違えやすいところ

- 切り上げの割り算は、`-(-x // a)` と書けます。

## 覚えておきたいこと

`a i + b j = r` の解は、**i が b おき**に並ぶ。範囲の中の個数を割り算で数える。

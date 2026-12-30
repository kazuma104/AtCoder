# ABC322 G - Two Kinds of Base

[問題ページ](https://atcoder.jp/contests/abc322/tasks/abc322_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい桁から決めると、答えは1つだけ**

## 問題の要約

数字の列 S を、a 進数と b 進数で読んだ値の差がちょうど X になる組 (S, a, b) は何通りですか（998244353 で割った余り）。S の数字は `min(10, a, b)` より小さく、先頭は 0 ではなく、a, b ≤ N です。

- N ≤ 10^9、X ≤ 2×10^5

## 考え方

X ≥ 1 なので、`a > b` です。桁ごとの差を `w_i = a^i − b^i` とすると、

```
S_1 w_1 + S_2 w_2 + … = X   （S_i は下から i 桁目。一番下の桁は何でもよい）
```

となります。一番下の桁は、差に関係しないので `min(10, b)` 通りです。

### 上の桁から決まる

w_i は、それより下の桁を全部最大にした合計より大きくなります（b 以下の数字しか使えないから）。だから、a と b を決めると、上の桁から「できるだけ大きく」取るしかなく、**S は多くても1通り**です。

### 2桁のとき

`S_1 × (a − b) = X` です。S_1 = d を X の約数（1〜9）から決めると、a − b = X ÷ d です。b は `d + 1` から `N − X÷d` までで、それぞれ `min(10, b)` 通りです。

### 3桁以上のとき

`w_2 = (a − b)(a + b) ≤ X` でなければなりません。このような組 (a, b) は、数十万個しかないので、全部調べて、上の桁から順に決めます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 2
```

出力
```text
5
```

条件に合う組は5個です。

## コード

```python
def main():
    N, X = map(int, input().split())
    MOD = 998244353
    ans = 0

    def ways(b):  # Σ_{i=1}^{b} min(10, i)
        if b <= 0:
            return 0
        if b <= 10:
            return b * (b + 1) // 2
        return 55 + 10 * (b - 10)

    # 2 桁
    for d in range(1, 10):
        if X % d == 0:
            top = N - X // d
            if top >= d + 1:
                ans += ways(top) - ways(d)
    # 3 桁以上
    diff = 1
    while diff * (diff + 4) <= X:  # b >= 2
        b = 2
        while diff * (2 * b + diff) <= X and b + diff <= N:
            a = b + diff
            w = [diff]
            p, q = a, b
            while True:
                p *= a
                q *= b
                if p - q > X:
                    break
                w.append(p - q)
            limit = min(10, b)
            rest = X
            for x in reversed(w):
                d = rest // x
                if d >= limit:
                    break
                rest -= d * x
            else:
                if rest == 0:
                    ans += limit
            b += 1
        diff += 1
    print(ans % MOD)


main()
```

計算量：O(X log X × 桁数)

## 間違えやすいところ

- 1桁の S では差が 0 なので、条件を満たしません。

## 覚えておきたいこと

「2つの進数の差」は、**桁ごとの重みの差**で表す。上の桁の重みが大きければ、取り方は1通り。

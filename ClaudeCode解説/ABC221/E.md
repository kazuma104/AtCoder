# ABC221 E - LEQ

[問題ページ](https://atcoder.jp/contests/abc221/tasks/abc221_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両端を決めて、間は自由**

## 問題の要約

数列から2つ以上を選んで（順番はそのまま）、「最初 ≤ 最後」となる選び方は何通りですか（998244353 で割った余り）。

- N ≤ 3×10^5

## 考え方

最初の番号 i と最後の番号 j を決めます（A_i ≤ A_j）。その間の `j − i − 1` 個は、選んでも選ばなくてもよいので `2^(j−i−1)` 通りです。

```
答え = Σ_j 2^(j−1) × Σ_{i<j, A_i ≤ A_j} (1/2)^i
```

と分けられます。左から順に見ながら、「値が A_j 以下の、`(1/2)^i` の合計」が分かればよいです。これは、値を番号にした **BIT** で求められます。

値は 10^9 まであるので、座標圧縮しておきます。

## 小さい例で確認

入力
```text
3
1 2 1
```

出力
```text
3
```

(1,2), (1,1), (1,2,1) の3通りです。

## コード

```python
def main():
    N = int(input())
    A = list(map(int, input().split()))
    MOD = 998244353
    rank = {a: i for i, a in enumerate(sorted(set(A)), 1)}
    SIZE = len(rank)
    tree = [0] * (SIZE + 1)
    HALF = (MOD + 1) // 2

    ans = 0
    power = HALF  # 2^(j-1)
    inverse = 1  # (1/2)^j
    for a in A:
        a = rank[a]
        total = 0
        x = a
        while x > 0:
            total += tree[x]
            x -= x & -x
        ans = (ans + total % MOD * power) % MOD
        x = a
        while x <= SIZE:
            tree[x] += inverse
            x += x & -x
        power = power * 2 % MOD
        inverse = inverse * HALF % MOD
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- `2^(j−i−1)` を、j だけの部分と i だけの部分に分けるのがポイントです。

## 覚えておきたいこと

両端だけに条件がある部分列は、**端の組 × 2^(間の個数)**。BIT で足し合わせる。

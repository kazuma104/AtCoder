# ABC239 Ex - Dice Product 2

[問題ページ](https://atcoder.jp/contests/abc239/tasks/abc239_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：切り捨ての割り算の値でまとめる**

## 問題の要約

1 から始めて、1〜N の目が等しく出るサイコロを振り、出た目を掛けていきます。数が M を超えるまでに振る回数の期待値を求めてください（mod 10^9+7）。

- N, M ≤ 10^9

## 考え方

### 式を立てる

`E(m)` = 「あと m 倍までなら超えない」ときに、これから振る回数の期待値、とします。`E(0) = 0` です。目 x が出ると、残りは `m ÷ x`（切り捨て）になります。

```
E(m) = 1 + (1/N) × Σ_{x=1}^{N} E(m ÷ x)
```

x = 1 のときは E(m) 自身なので、左に移すと、

```
E(m) × (N − 1) = N + Σ_{x=2}^{N} E(m ÷ x)
```

### 同じ値をまとめる

`m ÷ x` の値は、多くても約 `2√m` 種類しかありません。同じ値になる x の範囲をまとめて計算します。

また、出てくる m は、全部「M ÷ (何か)」の形なので、約 `2√M` = 6万種類だけです。全体の計算は約 `M^(3/4)` の数倍で、2000万回ほどです。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 1
```

出力
```text
2
```

2 が出るまでの回数の期待値で、2回です。

## コード

```python
def main():
    N, M = map(int, input().split())
    MOD = 10**9 + 7
    root = int(M**0.5)
    small = [0] * (root + 2)  # small[m] = E(m)
    large = [0] * (root + 2)  # large[i] = E(M ÷ i)
    inverse = pow(N - 1, MOD - 2, MOD)

    def solve(m):
        total = N
        x = 2
        last = min(N, m)
        while x <= last:
            q = m // x
            end = min(m // q, last)  # 同じ商になる最後の x
            e = small[q] if q <= root else large[M // q]
            total += e * (end - x + 1) % MOD
            x = end + 1
        return total % MOD * inverse % MOD

    for m in range(1, root + 1):
        small[m] = solve(m)
    for i in range(root + 1, 0, -1):
        if M // i > root:
            large[i] = solve(M // i)
    print(large[1] if M > root else small[M])


main()
```

計算量：O(M^(3/4))

## 間違えやすいところ

- x が m より大きいと残りが 0 になり、それで終わりなので、足す必要はありません。

## 覚えておきたいこと

`M ÷ x`（切り捨て）が出てくる式は、**同じ商になる範囲をまとめる**。

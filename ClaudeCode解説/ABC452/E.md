# ABC452 E - You WILL Like Sigma Problem

[問題ページ](https://atcoder.jp/contests/abc452/tasks/abc452_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：i mod j = i − j × ⌊i ÷ j⌋**

## 問題の要約

`Σ_i Σ_j A_i × B_j × (i mod j)` を、998244353 で割った余りで求めてください。

- N, M ≤ 5×10^5

## 考え方

`i mod j = i − j × ⌊i ÷ j⌋` と直します。j を決めたとき、

```
Σ_i A_i (i mod j) = Σ_i i A_i − j × Σ_i A_i ⌊i ÷ j⌋
```

前の項は、j によらない1つの値です。

後ろの `⌊i ÷ j⌋` は、「i 以下の j の倍数の個数」です。だから、

```
Σ_i A_i ⌊i ÷ j⌋ = Σ_{j の倍数 t} （A_t + A_{t+1} + … + A_N）
```

後ろからの**累積和**を作っておけば、j の倍数を順に見るだけです。倍数の個数は、全部の j で `N/1 + N/2 + N/3 + …` ≒ N log N 個なので、間に合います。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2
1 2 3
1 1
```

出力
```text
4
```

j = 2 で 1×1 + 2×0 + 3×1 = 4 です。

## コード

```python
def main():
    MOD = 998244353
    N, M = map(int, input().split())
    A = [0] + list(map(int, input().split()))
    B = [0] + list(map(int, input().split()))
    whole = sum([i * A[i] for i in range(N + 1)])
    suffix = A + [0]
    for i in range(N, -1, -1):
        suffix[i] += suffix[i + 1]
    ans = 0
    for j in range(1, M + 1):
        s = 0
        for t in range(j, N + 1, j):
            s += suffix[t]
        ans = (ans + B[j] * ((whole - j * s) % MOD)) % MOD
    print(ans)


main()
```

計算量：O(M + N log N)

## 間違えやすいところ

- j が i より大きいときは、i mod j = i です（倍数がないので、式は自動的に正しい）。

## 覚えておきたいこと

余りは**切り捨ての割り算**に直す。j の倍数を全部見ても、合計は N log N。

# ABC353 D - Another Sigma Problem

[問題ページ](https://atcoder.jp/contests/abc353/tasks/abc353_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右の数の桁数ごとに、左の合計をずらす**

## 問題の要約

`f(x, y)` = x と y を文字列としてつなげた数、とします（f(3, 14) = 314）。数列 A の全部の組 (i < j) の f の合計を求めてください（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

y が d 桁なら、`f(x, y) = x × 10^d + y` です。

j を右の数として左から順に見ると、j の分は、

```
（A_1 〜 A_{j−1} の合計） × 10^{A_j の桁数} + （j − 1） × A_j
```

です。左の合計を持ちながら進めば、O(N) で計算できます。

## 小さい例で確認

入力
```text
3
3 14 15
```

出力
```text
2044
```

314 + 315 + 1415 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
total = 0  # 左にある数の合計
ans = 0
for i, a in enumerate(A):
    ans += total * 10 ** len(str(a)) + i * a
    total = (total + a) % MOD
print(ans % MOD)
```

計算量：O(N)

## 間違えやすいところ

- 10^9 は10桁です。桁数を9までと決めつけないようにします。

## 覚えておきたいこと

数をつなげるのは、**左の数を 10^(右の桁数) 倍して足す**こと。

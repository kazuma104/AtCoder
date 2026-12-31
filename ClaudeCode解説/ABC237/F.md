# ABC237 F - |LIS| = 3

[問題ページ](https://atcoder.jp/contests/abc237/tasks/abc237_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：LISの最後の値を状態に持つ**

## 問題の要約

長さ N、値 1〜M の数列で、最長増加部分列（LIS）の長さがちょうど 3 のものは何個ですか（998244353 で割った余り）。

- N ≤ 1000、M ≤ 10

## 考え方

LIS を求める有名な方法では、「長さ k の増加部分列の、**最後の値の最小** `last[k]`」を持ちます。新しい値 x が来たら、**x 以上の last の中で一番小さいもの**を x に置き換えます。

長さは 3 までなので、`(last[1], last[2], last[3])` = (a, b, c) を状態にします。まだないものは M+1 とします。

新しい x について、

- x ≤ a → (x, b, c)
- x ≤ b → (a, x, c)
- x ≤ c → (a, b, x)
- それより大きい → LIS が 4 になるので、数えない

最後に c が M 以下の状態を全部足せば答えです。状態は a < b < c なので数百通りしかありません。

## 小さい例で確認

入力
```text
4 3
```

出力
```text
9
```

1, 2, 3 をこの順に含む長さ4の列です。

## コード

```python
from collections import defaultdict

N, M = map(int, input().split())
MOD = 998244353
NONE = M + 1  # まだない
dp = {(NONE, NONE, NONE): 1}
for _ in range(N):
    new = defaultdict(int)
    for (a, b, c), ways in dp.items():
        ways %= MOD
        for x in range(1, M + 1):
            if x <= a:
                new[x, b, c] += ways
            elif x <= b:
                new[a, x, c] += ways
            elif x <= c:
                new[a, b, x] += ways
    dp = new
print(sum(ways for (a, b, c), ways in dp.items() if c <= M) % MOD)
```

計算量：O(N × M^4)（実際はずっと少ない）

## 間違えやすいところ

- 「狭義」の増加なので、同じ値 x = a のときも a を置き換えるだけです。

## 覚えておきたいこと

LIS の長さが小さいなら、**last の組をそのまま状態**にして数える。

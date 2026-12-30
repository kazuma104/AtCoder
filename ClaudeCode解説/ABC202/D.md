# ABC202 D - aab aba baa

[問題ページ](https://atcoder.jp/contests/abc202/tasks/abc202_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭の文字から決める**

## 問題の要約

a を A 個、b を B 個使った文字列を辞書順に並べたとき、K 番目を答えてください。

- A, B ≤ 30

## 考え方

先頭から1文字ずつ決めます。

先頭を `a` にすると、残りは a が A−1 個、b が B 個なので、`C(A−1+B, B)` 通りの文字列があります。これらは、先頭が `b` のものより前に並びます。

- K がこの個数以下 → 先頭は `a`
- そうでない → 先頭は `b`。K から、この個数を引く

これを最後まで繰り返します。

## 小さい例で確認

入力
```text
2 1 2
```

出力
```text
aba
```

aab, aba, baa の2番目です。

## コード

```python
from math import comb

A, B, K = map(int, input().split())
answer = []
while A > 0 or B > 0:
    ways = comb(A - 1 + B, B) if A > 0 else 0  # a から始まる個数
    if K <= ways:
        answer.append("a")
        A -= 1
    else:
        answer.append("b")
        K -= ways
        B -= 1
print("".join(answer))
```

計算量：O(A + B)

## 間違えやすいところ

- 全部の文字列を作ると、最大で約 10^17 個になります。

## 覚えておきたいこと

「辞書順で K 番目」は、**先頭から、個数を数えて**決める。

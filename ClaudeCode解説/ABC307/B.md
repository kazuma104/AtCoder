# ABC307 B - racecar

[問題ページ](https://atcoder.jp/contests/abc307/tasks/abc307_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つなげ方を全部試す**

## 問題の要約

N 個の文字列から、違う 2 つを順に選んでつなげて、回文にできるなら `Yes`、できないなら `No` を出力してください。

- N ≤ 100、長さは 50 以下

## 考え方

選び方は `N × (N − 1)` で約 1 万通りです。順番が違えば別の文字列なので、`permutations` で全部試します。

## 小さい例で確認

入力
```text
5
ab
ccef
da
a
fe
```

出力
```text
Yes
```

`ab` + `a` = `aba` です。

## コード

```python
from itertools import permutations

N = int(input())
S = [input() for _ in range(N)]
print("Yes" if any((a + b) == (a + b)[::-1] for a, b in permutations(S, 2)) else "No")
```

計算量：O(N² × 長さ)

## 間違えやすいところ

- 同じ文字列を 2 回使うことはできません。

## 覚えておきたいこと

順番が大事な選び方は `permutations`、大事でなければ `combinations`。

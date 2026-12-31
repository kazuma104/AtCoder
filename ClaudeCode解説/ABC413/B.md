# ABC413 B - cat 2

[問題ページ](https://atcoder.jp/contests/abc413/tasks/abc413_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つなげた結果を集合に入れる**

## 問題の要約

N 個の違う文字列から、違う 2 つを順に選んでつなげます。できる文字列は何種類か求めてください。

- N ≤ 100

## 考え方

選び方は約 1 万通りなので、全部作って集合に入れ、個数を数えます。

## 小さい例で確認

入力
```text
4
at
atco
coder
der
```

出力
```text
11
```

12 通りのうち、`at + coder` と `atco + der` が同じです。

## コード

```python
from itertools import permutations

N = int(input())
S = [input() for _ in range(N)]
print(len({a + b for a, b in permutations(S, 2)}))
```

計算量：O(N²)

## 間違えやすいところ

- 違う組でも、同じ文字列になることがあります。

## 覚えておきたいこと

できるものの種類は、**集合の大きさ**。

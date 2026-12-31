# ABC155 C - Poll

[問題ページ](https://atcoder.jp/contests/abc155/tasks/abc155_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番多いものを全部**

## 問題の要約

N 枚の投票用紙に書かれた文字列のうち、一番多く書かれたものを全部、辞書順に出力してください。

- N ≤ 2×10^5

## 考え方

`Counter` で、文字列ごとの個数を数えます。

個数の最大値を求めて、同じ個数の文字列を集め、辞書順に並べて出力します。

## 小さい例で確認

入力
```text
5
b
a
b
a
c
```

出力
```text
a
b
```

a と b が2回ずつです。

## コード

```python
import sys
from collections import Counter
input = sys.stdin.readline

N = int(input())
count = Counter(input().strip() for _ in range(N))
most = max(count.values())
for s in sorted(s for s, c in count.items() if c == most):
    print(s)
```

計算量：O(N log N)

## 間違えやすいところ

- 最大のものは1つとは限りません。

## 覚えておきたいこと

「最大のものを全部」は、**最大値を求めてから集め直す**。

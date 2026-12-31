# ABC143 B - TAKOYAKI FESTIVAL 2019

[問題ページ](https://atcoder.jp/contests/abc143/tasks/abc143_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つの組を全部足す**

## 問題の要約

N 個の数から 2 つ選ぶ全部の組について、積を足した値を求めてください。

- N ≤ 50

## 考え方

組は多くても 1225 個なので、`combinations(d, 2)` で全部足します。

## 小さい例で確認

入力
```text
3
3 1 2
```

出力
```text
11
```

3 + 6 + 2 = 11 です。

## コード

```python
from itertools import combinations

N = int(input())
d = map(int, input().split())
print(sum(a * b for a, b in combinations(d, 2)))
```

計算量：O(N²)

## 間違えやすいところ

- 同じ組を 2 回数えたり、自分同士を掛けたりしないようにします。

## 覚えておきたいこと

2 つ選ぶ組は `combinations`。N が大きいときは `(合計² − 2乗の合計) ÷ 2` で求まる。

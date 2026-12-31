# ABC100 D - Patisserie ABC

[問題ページ](https://atcoder.jp/contests/abc100/tasks/abc100_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：符号を全部試す**

## 問題の要約

N 個のケーキに3つの値（負もある）があります。M 個選んで、「3つの合計の絶対値の和」を最大にしてください。

- N ≤ 1000

## 考え方

### 絶対値を外す

絶対値は、「プラスのまま」か「マイナスを付ける」かの大きい方です。

```
|X| = max(X, −X)
```

だから、3つの合計それぞれの符号を `±` で決め打ちします。組み合わせは 2³ = 8 通りです。

### 符号を決めれば簡単

符号 (s, t, u) を決めると、ケーキ1つの価値は `s×x + t×y + u×z` という1つの数になります。あとは、大きい方から M 個選ぶだけです。

8通りの最大値が答えです。正しくない符号を選んだ場合は、本当の絶対値の和以下になるだけなので、最大を取れば正しい答えになります。

## 小さい例で確認

入力
```text
3 2
1 2 3
-4 -5 1
2 -1 -9
```

出力
```text
16
```

2つ目と3つ目を選ぶと、合計は (−2, −6, −8) で 16 です。ほかの2通りの選び方は、どちらも 10 です。

## コード

```python
from itertools import product

N, M = map(int, input().split())
cakes = [tuple(map(int, input().split())) for _ in range(N)]

best = 0
for s, t, u in product((1, -1), repeat=3):
    values = sorted((s * x + t * y + u * z for x, y, z in cakes), reverse=True)
    best = max(best, sum(values[:M]))
print(best)
```

計算量：O(8 × N log N)

## 間違えやすいところ

- 1個ずつの絶対値の和が大きいものを選ぶ方法は、間違いです。合計すると打ち消し合うことがあります。

## 覚えておきたいこと

**絶対値の最大化**は、符号を全部試して外す。

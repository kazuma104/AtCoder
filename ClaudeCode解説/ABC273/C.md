# ABC273 C - (K+1)-th Largest Number

[問題ページ](https://atcoder.jp/contests/abc273/tasks/abc273_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：種類ごとの個数を大きい順に**

## 問題の要約

数列 A について、K = 0〜N−1 のそれぞれで、「A_i より大きい数が A の中にちょうど K 種類ある」ような i の個数を求めてください。

- N ≤ 2×10^5

## 考え方

A の数の種類を**大きい順**に並べると、

- 一番大きい数：より大きい種類は 0
- 2番目に大きい数：1種類
- 3番目：2種類
- …

です。だから、K 番目（0 から数える）に大きい種類の**個数**が、そのまま答えです。

種類の数より大きい K では 0 です。個数は `Counter` で数えます。

## 小さい例で確認

入力
```text
4
5 2 5 1
```

出力
```text
2
1
1
0
```

5 が2個、2 が1個、1 が1個です。

## コード

```python
from collections import Counter

N = int(input())
count = Counter(map(int, input().split()))
ans = [count[x] for x in sorted(count, reverse=True)]
ans += [0] * (N - len(ans))
print("\n".join(map(str, ans)))
```

計算量：O(N log N)

## 間違えやすいところ

- 「何個」ではなく「何種類」です。同じ数は1種類と数えます。

## 覚えておきたいこと

「自分より大きいものが何種類」は、**種類を大きい順に並べた番号**。

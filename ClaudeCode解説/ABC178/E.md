# ABC178 E - Dist Max

[問題ページ](https://atcoder.jp/contests/abc178/tasks/abc178_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：x+y と x−y**

## 問題の要約

平面上の N 個の点の中で、2点のマンハッタン距離 `|x1 − x2| + |y1 − y2|` の最大値を求めてください。

- N ≤ 2×10^5

## 考え方

絶対値を外すと、マンハッタン距離は次の2つの大きい方です。

```
|(x1 + y1) − (x2 + y2)|  と  |(x1 − y1) − (x2 − y2)|
```

だから、全部の点について `x + y` と `x − y` を計算し、それぞれの「最大 − 最小」のうち、大きい方が答えです。

## 小さい例で確認

入力
```text
3
1 1
2 4
3 2
```

出力
```text
4
```

x+y は 2, 6, 5 で差が 4。x−y は 0, −2, 1 で差が 3 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
plus, minus = [], []
for _ in range(N):
    x, y = map(int, input().split())
    plus.append(x + y)
    minus.append(x - y)
print(max(max(plus) - min(plus), max(minus) - min(minus)))
```

計算量：O(N)

## 間違えやすいところ

- 全部の組を調べると、約200億回になります。

## 覚えておきたいこと

マンハッタン距離は、**x+y と x−y** に変えると簡単になる。

# ABC197 E - Traveler

[問題ページ](https://atcoder.jp/contests/abc197/tasks/abc197_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左端か右端で終わる**

## 問題の要約

数直線の上に、色の付いた N 個のボールがあります。0 から出発し、色の番号の小さい順に全部集めて 0 に戻る最短の時間を求めてください。

- N ≤ 2×10^5

## 考え方

同じ色のボールを全部集めるには、その色の**左端 L と右端 R の両方**に行けば十分です。間のボールは通り道で拾えます。

1つの色を集め終わる場所は、L か R のどちらかにするのが最善です。

- R で終わる：前の場所 → L → R（`|前 − L| + (R − L)`）
- L で終わる：前の場所 → R → L（`|前 − R| + (R − L)`）

色ごとに「L で終わる最短」と「R で終わる最短」の2つを持って、順に計算します。

## 小さい例で確認

入力
```text
3
1 1
-1 1
2 2
```

出力
```text
6
```

0 → −1 → 1 → 2 → 0 で 1+2+1+2 = 6 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
balls = {}
for _ in range(N):
    x, c = map(int, input().split())
    if c in balls:
        l, r = balls[c]
        balls[c] = (min(l, x), max(r, x))
    else:
        balls[c] = (x, x)

states = [(0, 0)]  # (今の場所, かかった時間)
for c in sorted(balls):
    l, r = balls[c]
    end_right = min(t + abs(p - l) for p, t in states) + r - l
    end_left = min(t + abs(p - r) for p, t in states) + r - l
    states = [(l, end_left), (r, end_right)]
print(min(t + abs(p) for p, t in states))
```

計算量：O(N log N)

## 間違えやすいところ

- いつも近い方の端から行くと、次の色で損をすることがあります。

## 覚えておきたいこと

範囲を全部まわるなら、**端で終わる2通り**だけを考える。

# ABC461 C - Variety

[問題ページ](https://atcoder.jp/contests/abc461/tasks/abc461_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：まず M 種類の一番よいもの、残りは高い順**

## 問題の要約

色と価値のある N 個の宝石から、K 個を選びます。色が M 種類以上なければなりません。価値の合計の最大を求めてください。

- N ≤ 2×10^5

## 考え方

色ごとに、一番価値の高い宝石を「**代表**」とします。

1. 代表の中から、価値の高い順に M 個選ぶ（これで M 種類になる）
2. 残りの宝石全部（ほかの代表も入れる）から、価値の高い順に K − M 個選ぶ

M 種類以上を選ぶときは、少なくとも M 個の違う色の代表を選ぶのが得です（同じ色の低いものを、代表に取りかえればよい）。その M 個は、代表の中で高い方からにして、損をしません。

## 小さい例で確認

入力
```text
4 2 2
1 10
1 9
2 3
3 5
```

出力
```text
15
```

代表は 10, 3, 5 です。10 と 5 を選びます。

## コード

```python
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, K, M = data[:3]
jewels = sorted(zip(data[4::2], data[3::2]), reverse=True)
seen = set()
best = []  # 代表（高い順）
others = []
for v, c in jewels:
    if c in seen:
        others.append(v)
    else:
        seen.add(c)
        best.append(v)
rest = sorted(others + best[M:], reverse=True)
print(sum(best[:M]) + sum(rest[:K - M]))
```

計算量：O(N log N)

## 間違えやすいところ

- 代表でも、上位 M 個に入らなかったものは、2 の候補に入れます。

## 覚えておきたいこと

「M 種類以上」は、**先に M 種類を確保して**、残りを自由に選ぶ。

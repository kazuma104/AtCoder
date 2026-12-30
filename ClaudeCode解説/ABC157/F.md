# ABC157 F - Yakiniku Optimization Problem

[問題ページ](https://atcoder.jp/contests/abc157/tasks/abc157_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：時間で二分探索 + 円の交点**

## 問題の要約

N 枚の肉があります。熱源からの距離 × c_i 秒で焼けます。熱源を1か所に置いて、K 枚以上が焼けるまでの時間の最小値を求めてください。

- N ≤ 60

## 考え方

### 時間 T で足りるか

肉 i が T 秒以内に焼けるのは、熱源が「肉 i を中心とする、**半径 T ÷ c_i の円**」の中にあるときです。だから、「K 個以上の円に入る点があるか」を調べます。T が大きいほど円も大きいので、T を二分探索します。

### 調べる点

円が重なる部分があるとき、その部分の角は、必ず**2つの円の交点**です。または、小さい円がまるごと入っている場合で、そのときは**円の中心**で調べれば十分です。

だから、候補の点は、中心 N 個と、2つの円の交点（最大 `N(N−1)` 個）だけです。

それぞれの候補が何個の円に入るかを数えます。ちょうど円の上にある点なので、計算の誤差のために、少しだけ余裕を持たせてくらべます。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2 2
0 0 1
4 0 1
```

出力
```text
2.0
```

真ん中 (2, 0) に置くと、どちらも2秒です。

## コード

```python
import numpy as np

N, K = map(int, input().split())
meats = [tuple(map(int, input().split())) for _ in range(N)]
P = np.array([complex(x, y) for x, y, c in meats])  # 点を複素数で表す
C = np.array([c for x, y, c in meats], dtype=float)

i, j = np.triu_indices(N, 1)  # 全部の組
between = P[j] - P[i]
length = np.abs(between)
direction = between / length  # i から j への向き


def possible(T):
    r = T / C
    # 2つの円の交点：i から direction の向きに a、横に ±b
    a = (length**2 + r[i]**2 - r[j]**2) / (2 * length)
    b2 = r[i]**2 - a**2
    ok = b2 >= 0  # 交わる組だけ
    foot = P[i][ok] + direction[ok] * a[ok]
    side = direction[ok] * 1j * np.sqrt(b2[ok])
    points = np.concatenate([P, foot + side, foot - side])
    seconds = np.abs(points[:, None] - P[None, :]) * C
    return bool(((seconds <= T + 1e-7).sum(axis=1) >= K).any())


low, high = 0.0, 300000.0
for _ in range(60):
    middle = (low + high) / 2
    if possible(middle):
        high = middle
    else:
        low = middle
print(high)
```

計算量：O(N³ × 二分探索の回数)

## 間違えやすいところ

- K = 1 のときは 0 秒です。誤差のためとても小さい数になりますが、正解と判定される範囲です。

## 覚えておきたいこと

「どこに置くか」は、**円の交点と中心だけ**を候補にできる。

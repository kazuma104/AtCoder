# ABC075 D - Axis-Parallel Rectangle

[問題ページ](https://atcoder.jp/contests/abc075/tasks/abc075_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：座標の候補をしぼる**

## 問題の要約

平面に N 個の点があります。各辺が軸に平行で、K 個以上の点を含む長方形（辺の上も含む）の、最小の面積を求めてください。

- N ≤ 50

## 考え方

最小の長方形は、4つの辺がどれも**点に触れている**はずです。触れていなければ、もっと縮められるからです。

だから、左右の辺の x 座標と、上下の辺の y 座標は、点の座標から選べば十分です。

### 計算量を減らす

左右を決めると（約1200通り）、その間にある点だけが対象です。それらの点を y の順に並べ、**連続する K 個**を選べば、縦が一番短くなります。

## 小さい例で確認

入力
```text
4 2
0 0
1 5
3 1
10 10
```

出力
```text
3
```

(0,0) と (3,1) を含む長方形で、3×1 = 3 です。

## コード

```python
N, K = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(N)]
xs = sorted(x for x, y in points)

best = float("inf")
for i in range(N):
    for j in range(i + 1, N):
        left, right = xs[i], xs[j]
        # 左右の間にある点を、y の順に並べる
        ys = sorted(y for x, y in points if left <= x <= right)
        for k in range(len(ys) - K + 1):
            height = ys[k + K - 1] - ys[k]
            best = min(best, (right - left) * height)
print(best)
```

計算量：O(N³ log N)

## 間違えやすいところ

- 座標は 10^9 までありますが、候補は点の座標だけで十分です。

## 覚えておきたいこと

図形の最小化は、**点に触れる位置だけ**を候補にする。

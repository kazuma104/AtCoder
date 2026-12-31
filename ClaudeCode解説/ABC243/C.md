# ABC243 C - Collision 2

[問題ページ](https://atcoder.jp/contests/abc243/tasks/abc243_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ごとに、右向きの一番左と左向きの一番右**

## 問題の要約

N 人が平面にいて、一斉に右か左へ同じ速さで歩きます。反対向きの人とぶつかることがあるか判定してください。

- N ≤ 2×10^5

## 考え方

ぶつかるのは、**y 座標が同じ**2人で、「右向きの人が、左向きの人より左にいる」ときです。

y ごとに、

- 右向きの人の x の**最小**
- 左向きの人の x の**最大**

だけを覚えます。最小 < 最大 なら、その2人がぶつかります。

## 小さい例で確認

入力
```text
3
2 3
1 1
4 1
RRL
```

出力
```text
Yes
```

(1,1) の右向きと (4,1) の左向きがぶつかります。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
points = [tuple(map(int, input().split())) for _ in range(N)]
S = input().strip()
right = {}  # 右向きの人の x の最小
left = {}  # 左向きの人の x の最大
for (x, y), c in zip(points, S):
    if c == "R":
        right[y] = min(right.get(y, x), x)
    else:
        left[y] = max(left.get(y, x), x)
print("Yes" if any(y in left and x < left[y] for y, x in right.items()) else "No")
```

計算量：O(N)

## 間違えやすいところ

- 全部の2人組を調べると、200億通りになります。

## 覚えておきたいこと

「条件を満たす2人がいるか」は、**一番ありそうな2人（最小と最大）**だけを調べる。

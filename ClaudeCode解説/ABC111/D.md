# ABC111 D - Robot Arms

[問題ページ](https://atcoder.jp/contests/abc111/tasks/arc103_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2の累乗の腕**

## 問題の要約

長さの決まった腕を順につなぎ、それぞれ上下左右の好きな向きに向けます。N 個の点のどれにも先端を届かせられる腕の長さの組と、向きを答えてください。できなければ −1 です。

- 腕は40本以下、座標は ±10^9

## 考え方

### 偶奇の条件

腕を全部使うと、`x + y` の偶奇は、腕の長さの合計の偶奇と同じになります。だから、全部の点で `x + y` の偶奇がそろっていなければ −1 です。

### 2の累乗を使う

長さ `1, 2, 4, ..., 2^30` の腕を使うと、`|x| + |y| < 2^31` で `x + y` が奇数の点には、全部届きます。

`x + y` が偶数のときは、長さ 1 の腕をもう1本足します。

### 向きの決め方

目標の点から考えて、**長い腕から順に**、x と y のうち絶対値の大きい方を減らす向きに使います。こうすると、残りの距離は、いつも残りの腕で届く範囲に収まり、最後にちょうど 0 になります。

## 小さい例で確認

入力
```text
2
1 0
0 -3
```

出力
```text
（省略）
```

出力は長いので省略します。どちらも x+y が奇数なので可能で、腕は 2^30 から 1 までの31本です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
points = [tuple(map(int, input().split())) for _ in range(N)]

parity = (points[0][0] + points[0][1]) % 2
if any((x + y) % 2 != parity for x, y in points):
    print(-1)
else:
    arms = [1 << k for k in range(30, -1, -1)]  # 長い順
    if parity == 0:
        arms.append(1)
    print(len(arms))
    print(*arms)
    for x, y in points:
        mode = ""
        for d in arms:
            if abs(x) >= abs(y):  # 残りの大きい方を減らす
                if x >= 0:
                    mode += "R"
                    x -= d
                else:
                    mode += "L"
                    x += d
            else:
                if y >= 0:
                    mode += "U"
                    y -= d
                else:
                    mode += "D"
                    y += d
        print(mode)
```

計算量：O(31 N)

## 間違えやすいところ

- 腕は全部使う必要があります。「使わない」は選べないので、行き過ぎても次の腕で戻します。

## 覚えておきたいこと

いろいろな大きさに対応するには、**2の累乗**をそろえる。

# ABC467 D - Concentric Circles

[問題ページ](https://atcoder.jp/contests/abc467/tasks/abc467_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：中心は、2本の垂直二等分線の交わる点**

## 問題の要約

点 P, Q を通る円 C_1 と、点 R, S を通る円 C_2 で、中心が同じものがあるかを判定してください（テストケースは T 個）。

- 座標の絶対値 ≤ 10^9

## 考え方

P と Q を通る円の中心は、P と Q から同じ距離の点、つまり、PQ の**垂直二等分線**の上のどこかです。R と S についても同じです。

だから、2本の垂直二等分線に、共通の点があるかを調べます。

- PQ と RS が**平行でない**：2本の線も平行でないので、必ず交わる → Yes
- **平行**：2本の線も平行。同じ線のときだけ Yes

同じ線かどうかは、「PQ の真ん中の点と、RS の真ん中の点を結ぶ向きが、PQ と垂直か」で分かります。内積が 0 なら垂直です。真ん中の点は、2倍して整数のまま計算します。

## 小さい例で確認

入力
```text
3
0 0 2 0 1 5 1 9
0 0 2 0 0 5 2 5
0 0 2 0 1 5 3 5
```

出力
```text
Yes
Yes
No
```

3つ目は、線が x = 1 と x = 2 で、交わりません。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    for i in range(1, len(data), 8):
        px, py, qx, qy, rx, ry, sx, sy = data[i:i + 8]
        ax, ay = qx - px, qy - py
        bx, by = sx - rx, sy - ry
        if ax * by - ay * bx != 0:
            print("Yes")
            continue
        mx, my = px + qx - rx - sx, py + qy - ry - sy
        print("Yes" if ax * mx + ay * my == 0 else "No")


main()
```

計算量：O(T)

## 間違えやすいところ

- 小数で交点を計算すると、誤差で間違えます。

## 覚えておきたいこと

「2点から同じ距離」は**垂直二等分線**。平行は外積 0、垂直は内積 0。

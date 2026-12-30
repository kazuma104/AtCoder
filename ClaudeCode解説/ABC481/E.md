# ABC481 E - Most Brilliant Starry Sky

[問題ページ](https://atcoder.jp/contests/abc481/tasks/abc481_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直線を半回転させ、1個ずつ入れかわるのを数える**

## 問題の要約

N 個の星（どの2つも、原点と一直線に並ばない）があります。原点を通り、星を通らない直線で平面を2つに分けるとき、片方に入る星の個数の最大を求めてください（N の合計は 2×10^5 以下）。

## 考え方

直線を、原点を中心に回します。星を1つ通りすぎるたびに、その星が**反対側**へ移ります。同時に2つ以上を通ることはないので、半回転の間に、N 回だけ変わります。

片方の個数を c とすると、もう片方は N − c です。毎回、大きい方を答えの候補にします。

### 通りすぎる順番

星が下半分にあるときは、原点について反対側の点と考え、全部を**上半分**に集めます（どちら側だったかを覚えておく）。上半分の中での向きの順に並べれば、直線が通りすぎる順です。

向きの順は、`x ÷ y` の大きい順です。違う星の `x ÷ y` の差は、少なくとも 10^-18 くらいあります。小数では区別できないことがあるので、`x × 2^64 ÷ y`（切り捨て）という**大きい整数**でくらべます。

## 小さい例で確認

入力
```text
2
3
1 1
-1 1
0 -2
1
5 5
```

出力
```text
2
1
```

1つ目は、原点を囲む三角形なので、どう分けても 2 個までです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        stars = []
        c = 0  # 上側の個数
        for i in range(p + 1, p + 1 + 2 * N, 2):
            x, y = data[i], data[i + 1]
            side = 1
            if y < 0 or (y == 0 and x < 0):
                x, y, side = -x, -y, -1
            else:
                c += 1
            key = (x << 64) // y if y else 1 << 100
            stars.append((key, side))
        p += 1 + 2 * N
        stars.sort()
        best = max(c, N - c)
        for key, side in stars:
            c -= side
            best = max(best, c, N - c)
        out.append(best)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 角度を小数（atan2）で計算すると、とても近い星の順番を間違えます。

## 覚えておきたいこと

原点を通る直線の問題は、**半回転させて、1つずつ移す**。向きは整数でくらべる。

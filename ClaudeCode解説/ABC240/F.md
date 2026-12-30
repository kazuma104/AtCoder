# ABC240 F - Sum Sum Max

[問題ページ](https://atcoder.jp/contests/abc240/tasks/abc240_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2次関数の頂点を調べる**

## 問題の要約

C は「x_1 が y_1 個、x_2 が y_2 個、…」と続く数列です。B は C の累積和、A は B の累積和です。A の最大値を求めてください（T 個）。

- N の合計 ≤ 2×10^5、M ≤ 10^9、|x_i| ≤ 4

## 考え方

M が大きいので、「同じ x が続く部分」ごとに、まとめて計算します。

この部分の前での B の値を b、A の値を a とします。t 個進んだとき、

```
B = b + x × t
A = a + b × t + x × t(t+1)/2
```

A は t の **2次関数**です。最大になり得るのは、

- t = 1（最初）
- t = y（最後）
- B が正からマイナスに変わる直前（x < 0 で b > 0 のとき）：`b + x × t ≥ 0` となる最大の t、つまり `t = b ÷ (−x)`（切り捨て）

の3つだけです。それぞれを計算して、最大を更新します。

## 小さい例で確認

入力
```text
2
3 10
-1 2
2 3
-3 5
1 1
-1 1
```

出力
```text
4
-1
```

1つ目は、B が −1, −2, 0, 2, 4, 1, … で、A は最大 4 になります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    for _ in range(data[0]):
        N = data[pos]
        pos += 2
        a = b = 0
        best = -10**30
        for _ in range(N):
            x, y = data[pos], data[pos + 1]
            pos += 2
            points = [1, y]
            if x < 0 and b > 0:
                points.append(max(1, min(y, b // -x)))  # B が 0 以上の最後
            for t in points:
                best = max(best, a + b * t + x * t * (t + 1) // 2)
            a += b * y + x * y * (y + 1) // 2
            b += x * y
        print(best)


main()
```

計算量：O(N の合計)

## 間違えやすいところ

- 最大値がマイナスになることもあるので、最初の `best` を 0 にしてはいけません。

## 覚えておきたいこと

同じ数が続く部分の累積和の累積和は **2次関数**。端と頂点だけを調べる。

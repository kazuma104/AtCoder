# ABC343 E - 7x7x7

[問題ページ](https://atcoder.jp/contests/abc343/tasks/abc343_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つ目を固定して、残りの2つを動かす**

## 問題の要約

1辺が 7 の立方体を3つ置きます。ちょうど1個、ちょうど2個、3個全部に含まれる部分の体積が、それぞれ V_1, V_2, V_3 になる置き方があれば、1つ答えてください。

## 考え方

### 体積の合計

3つの立方体の体積の合計は `3 × 343` = 1029 で、2個に含まれる部分は2回、3個に含まれる部分は3回数えられます。だから、`V_1 + 2 V_2 + 3 V_3 = 1029` でなければ、置けません。この式が成り立てば、あとは V_2 と V_3 だけを合わせればよいです。

### 置き方を試す

1つ目を (0, 0, 0) に置きます。残りの2つは、向きを反対にしたり入れかえたりしても同じ形になるので、調べる範囲をしぼれます。

- 2つ目：それぞれの座標を反転させれば、0 以上にできる。7 より離れているのは、7 離れているのと同じ → 0〜7
- 3つ目：どちらとも重ならないほど離れたときも、−7〜7 の範囲で表せる → −7〜7

合わせて `8³ × 15³` = 約173万通りです。

### 重なりの体積

2つの立方体の重なりは、座標ごとの重なりの長さ `max(0, 7 − 差)` の積です。3つの重なりは、座標ごとに `max(0, （最小の位置）+ 7 − （最大の位置）)` の積です。

`V_2 = （2つずつの重なりの合計） − 3 V_3` となるものを探します。numpy で、3つ目の位置をまとめて計算します。

## 小さい例で確認

入力
```text
343 34 206
```

出力
```text
No
```

343 + 68 + 618 = 1029 ですが、できる置き方はありません。

## コード

```python
import numpy as np


def main():
    V1, V2, V3 = map(int, input().split())
    if V1 + 2 * V2 + 3 * V3 != 3 * 343:
        print("No")
        return
    p = np.arange(-7, 8)  # 3 つ目の位置（1 つの座標）
    # 2 つ目の位置 a ごとに、3 つ目の位置を動かしたときの重なりの長さ
    with_first = np.maximum(0, 7 - abs(p))
    with_second = [np.maximum(0, 7 - abs(p - a)) for a in range(8)]
    all_three = [np.maximum(0, np.minimum(p, 0) + 7 - np.maximum(p, a)) for a in range(8)]

    def volume(x, y, z):  # 3 つの座標の長さの積の表
        return x[:, None, None] * y[None, :, None] * z[None, None, :]

    first = volume(with_first, with_first, with_first)
    for a in range(8):
        for b in range(8):
            for c in range(8):
                three = volume(all_three[a], all_three[b], all_three[c])
                two = first + volume(with_second[a], with_second[b], with_second[c])
                two = two + (7 - a) * (7 - b) * (7 - c) - 3 * three
                found = np.argwhere((three == V3) & (two == V2))
                if len(found):
                    x, y, z = (found[0] - 7).tolist()
                    print("Yes")
                    print(0, 0, 0, a, b, c, x, y, z)
                    return
    print("No")


main()
```

計算量：O(8³ × 15³)

## 間違えやすいところ

- 3つ目は、マイナスの方向にもずらさなければなりません（2つ目と反対側に置く形がある）。

## 覚えておきたいこと

置き方を全部試すときは、**1つを固定**し、反転や入れかえで同じになるものを省く。

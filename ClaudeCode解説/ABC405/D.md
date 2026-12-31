# ABC405 D - Escape Route

[問題ページ](https://atcoder.jp/contests/abc405/tasks/abc405_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：非常口から逆に広げて、来た向きを書く**

## 問題の要約

H×W のマスに、通路・壁・非常口があります。全部の通路に、「矢印どおりに進むと、一番近い非常口に最短で着く」ように矢印を書いてください。

- H, W ≤ 1000

## 考え方

全部の非常口を同時に出発点にして、**幅優先探索**をします。

マス v から、まだ見ていない隣のマス u へ広がったとき、u から v へもどるのが、非常口への最短の1歩です。だから、u には「v の方を向いた矢印」を書きます。

- 上へ広がったら、下向き `v`
- 下へ広がったら、上向き `^`
- 左へ広がったら、右向き `>`
- 右へ広がったら、左向き `<`

まだ `.` のままのマスだけに広げれば、「見たかどうか」の印もいりません。

## 小さい例で確認

入力
```text
3 4
...E
.#..
....
```

出力
```text
（省略）
```

答えは1つとは限りません。右上の E へ向かう矢印を書きます。

## コード

```python
import sys


def main():
    H, W = map(int, input().split())
    w = W + 2
    grid = list("#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w)
    now = [i for i, c in enumerate(grid) if c == "E"]
    steps = ((-w, "v"), (w, "^"), (-1, ">"), (1, "<"))
    while now:
        after = []
        for v in now:
            for d, arrow in steps:
                if grid[v + d] == ".":
                    grid[v + d] = arrow
                    after.append(v + d)
        now = after
    for i in range(1, H + 1):
        print("".join(grid[i * w + 1:i * w + 1 + W]))


main()
```

計算量：O(HW)

## 間違えやすいところ

- 矢印は、広がった向きの**逆**です。

## 覚えておきたいこと

「一番近い所への道」は、**行き先から逆に幅優先探索**をして、来た向きを記録する。

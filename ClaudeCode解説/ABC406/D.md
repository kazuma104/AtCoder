# ABC406 D - Garbage Removal

[問題ページ](https://atcoder.jp/contests/abc406/tasks/abc406_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ごと・列ごとのリストと、「もうない」の印**

## 問題の要約

マス目に N 個のゴミがあります。「x 行目のゴミの個数を答えて、全部捨てる」「y 列目のゴミの個数を答えて、全部捨てる」を Q 回行ってください。

- H, W, N, Q ≤ 2×10^5

## 考え方

行ごと、列ごとに、ゴミの番号のリストを作っておきます。

質問が来たら、そのリストを見て、**まだ捨てられていない**ゴミを数えながら、捨てた印を付けます。その後、リストを空にします。

どのゴミも、行のリストで1回、列のリストで1回しか見られないので、全部で 2N 回です。

## 小さい例で確認

入力
```text
3 4 5
1 2
1 3
2 2
3 4
3 2
4
1 1
2 2
1 3
1 1
```

出力
```text
2
2
1
0
```

1行目の2個を捨てた後、2列目には (2,2), (3,2) が残っています。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, N = data[:3]
    lines = [None, [[] for _ in range(H + 1)], [[] for _ in range(W + 1)]]
    for i in range(N):
        lines[1][data[3 + 2 * i]].append(i)
        lines[2][data[4 + 2 * i]].append(i)
    gone = [False] * N
    out = []
    p = 3 + 2 * N
    for j in range(p + 1, p + 1 + 2 * data[p], 2):
        kind, x = data[j], data[j + 1]
        count = 0
        for i in lines[kind][x]:
            if not gone[i]:
                gone[i] = True
                count += 1
        lines[kind][x] = []
        out.append(count)
    print("\n".join(map(str, out)))


main()
```

計算量：O(H + W + N + Q)

## 間違えやすいところ

- リストを空にしないと、同じ行の質問がくり返されたとき、毎回全部見てしまいます。

## 覚えておきたいこと

一度消えたら終わりのものは、**印を付けて、リストを空にする**。見る回数の合計は少ない。

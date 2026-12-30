# ABC329 F - Colored Ball

[問題ページ](https://atcoder.jp/contests/abc329/tasks/abc329_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：少ない方を多い方に移して、箱を入れかえる**

## 問題の要約

N 個の箱に、色の付いたボールが1つずつあります。「箱 a のボールを全部箱 b に移し、箱 b の色の種類数を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

箱ごとに、色の**集合**を持ちます。そのまま移すと、大きな集合を何度も動かすことになり、間に合いません。

そこで、**小さい方の集合を、大きい方に入れます**。a の方が大きいときは、中身を入れかえてから、小さい方を大きい方に入れます。最後に、結果を b、空の集合を a とします。

1つの色が動くたびに、入っている集合の大きさは2倍以上になるので（同じ色が重なったものは消える）、動く回数は全体で O(N log N) です。

## 小さい例で確認

入力
```text
6 5
1 1 1 2 2 3
1 2
6 4
5 1
3 6
4 6
```

出力
```text
1
2
1
1
3
```

最後は、箱4の {2, 3} と箱6の {1} が合わさります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    box = [set()] + [{c} for c in data[2:2 + N]]
    out = []
    for i in range(2 + N, 2 + N + 2 * Q, 2):
        a, b = data[i], data[i + 1]
        if len(box[a]) > len(box[b]):
            box[a], box[b] = box[b], box[a]
        box[b] |= box[a]
        box[a] = set()
        out.append(len(box[b]))
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N + Q)

## 間違えやすいところ

- `box[a], box[b] = box[b], box[a]` は、集合の中身ではなく、名札だけを入れかえるので一瞬です。

## 覚えておきたいこと

集合の合体は、**小さい方を大きい方へ**。

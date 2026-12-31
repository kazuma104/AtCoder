# ABC455 D - Card Pile Query

[問題ページ](https://atcoder.jp/contests/abc455/tasks/abc455_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「自分のすぐ下のカード」だけを覚える**

## 問題の要約

N 個の山に、1枚ずつカードがあります。「カード C と、その上のカード全部を、（山の一番上にある）カード P の上に移す」を Q 回行います。最後の、山ごとの枚数を答えてください。

- N, Q ≤ 3×10^5

## 考え方

カードをまとめて動かしても、変わるのは「**C のすぐ下のカードが P になる**」ことだけです。C より上のカードの、すぐ下のカードは変わりません。

だから、`below[C] = P` と書きかえるだけで、操作は O(1) です。

### 最後の枚数

山 i の一番下のカードは、動かされていなければカード i のままです（空の山に積むことはない）。だから、カードごとに `below` をたどって一番下のカードを見つければ、それが山の番号です。

毎回たどると遅いので、たどった道のカードの答えを、まとめて書いておきます（同じ所を2回たどらない）。

## 小さい例で確認

入力
```text
4 3
1 2
3 1
1 4
```

出力
```text
0 1 0 3
```

3 は 1 の上に乗ったまま、4 の上へ移ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    below = [0] * (N + 1)
    for i in range(2, 2 + 2 * Q, 2):
        below[data[i]] = data[i + 1]
    bottom = [0] * (N + 1)
    count = [0] * (N + 1)
    for v in range(1, N + 1):
        path = []
        while bottom[v] == 0 and below[v] != 0:
            path.append(v)
            v = below[v]
        b = bottom[v] or v
        bottom[v] = b
        for u in path:
            bottom[u] = b
    for v in range(1, N + 1):
        count[bottom[v]] += 1
    print(*count[1:])


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 山の中身をリストで持って動かすと、1回に N 枚動くことがあります。

## 覚えておきたいこと

まとめて動かす操作は、**つながりが変わる所**だけを書きかえる。

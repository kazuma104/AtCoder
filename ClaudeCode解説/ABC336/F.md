# ABC336 F - Rotation Puzzle

[問題ページ](https://atcoder.jp/contests/abc336/tasks/abc336_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：始まりと終わりの両方から10回ずつ**

## 問題の要約

H×W のマスに 1〜HW の数が書かれています。(H−1)×(W−1) の長方形を選んで180度回す操作を20回以内行って、数を順番に並べられるか判定し、できるなら最小の回数を求めてください。

- H, W ≤ 8

## 考え方

操作は4種類（長方形の位置が4つ）あるので、20回だと `4^20` 通りになり、全部は試せません。

そこで、**最初の状態と、目標の状態の両方から**、10回ずつ広げます（**両側探索**）。

同じ操作を2回続けると元にもどるので、実際には、1回ごとに3通りです。10回で約 `4 × 3^9` = 8万通りなので、十分に調べられます。

操作は、もう1度行うと元にもどるので、目標からの探索も、同じ操作でできます。

両方で見つかった状態があれば、`（最初からの回数） + （目標からの回数）` の最小が答えです。

盤面は、1列に並べた `bytes` で持つと、速く、集合にも入れられます。

## 小さい例で確認

入力
```text
3 3
5 4 3
2 1 6
7 8 9
```

出力
```text
1
```

左上の 2×2 を180度回すと、1〜9 の順に並びます。

## コード

```python
from operator import itemgetter


def main():
    H, W = map(int, input().split())
    start = []
    for _ in range(H):
        start += map(int, input().split())
    # 操作ごとに、「新しい i 番目には、前の何番目が来るか」の表を作る
    operations = []
    for x in range(2):
        for y in range(2):
            order = list(range(H * W))
            for i in range(H - 1):
                for j in range(W - 1):
                    a = (i + x) * W + j + y
                    b = (H - 2 - i + x) * W + W - 2 - j + y
                    order[a] = b
            operations.append(itemgetter(*order))

    def search(first):
        dist = {first: 0}
        now = [first]
        for d in range(1, 11):
            nxt = []
            for s in now:
                for op in operations:
                    t = bytes(op(s))
                    if t not in dist:
                        dist[t] = d
                        nxt.append(t)
            now = nxt
        return dist

    A = search(bytes(start))
    B = search(bytes(range(1, H * W + 1)))
    answers = [d + B[s] for s, d in A.items() if s in B]
    print(min(answers) if answers else -1)


main()
```

計算量：O(4 × 3^9 × HW)

## 間違えやすいところ

- 20回をこえる場合は、できるとしても −1 です。

## 覚えておきたいこと

「20手以内」のような探索は、**両側から半分ずつ**。

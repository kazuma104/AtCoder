# ABC351 D - Grid and Magnet

[問題ページ](https://atcoder.jp/contests/abc351/tasks/abc351_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：止まるマスは、何度でも数えられる**

## 問題の要約

H×W のマスに磁石があります。磁石に隣り合うマスに入ると、そこから動けなくなります。スタートを選んで、行くことができるマスの個数の最大を求めてください。

- H, W ≤ 1000

## 考え方

マスは3種類です。

- 磁石：入れない
- 磁石の隣（止まるマス）：入れるが、そこから先へは進めない
- 自由なマス：進める

自由なマス同士のかたまりの中なら、どこから始めても、行けるマスは同じです。そこで、かたまりごとに探索し、「自由なマスの数 + まわりの止まるマスの数」を数えます。

止まるマスは、**いくつものかたまりから**入れることがあります。だから、「訪れた」の印は、かたまりの番号で付けておき、かたまりごとに新しく数えられるようにします。

自由なマスが1つもなければ、答えは 1 です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 5
.#...
.....
.#..#
```

出力
```text
9
```

公式の例と同じです。

## コード

```python
import sys


def main():
    input = sys.stdin.readline
    H, W = map(int, input().split())
    w = W + 2  # まわりを囲んで 1 列にする
    S = "?" * w + "".join("?" + input().strip() + "?" for _ in range(H)) + "?" * w
    # 0: 入れない、1: 止まる、2: 自由
    kind = [0 if c in "#?" else 2 for c in S]
    for v, c in enumerate(S):
        if c == "#":
            for u in (v + 1, v - 1, v + w, v - w):
                if kind[u] == 2:
                    kind[u] = 1
    mark = [0] * len(S)
    number = 0
    best = 1
    for s in range(len(S)):
        if kind[s] != 2 or mark[s]:
            continue
        number += 1
        mark[s] = number
        queue = [s]
        for v in queue:
            if kind[v] == 2:
                for u in (v + 1, v - 1, v + w, v - w):
                    if kind[u] and mark[u] != number:
                        mark[u] = number
                        queue.append(u)
        if len(queue) > best:
            best = len(queue)
    print(best)


main()
```

計算量：O(HW)

## 間違えやすいところ

- 止まるマスを「訪れた」にしたままにすると、別のかたまりから数えられなくなります。

## 覚えておきたいこと

何度も使われるマスは、**訪れた印を「何回目の探索か」の番号**にする。

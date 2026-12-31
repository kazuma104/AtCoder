# ABC378 D - Count Simple Paths

[問題ページ](https://atcoder.jp/contests/abc378/tasks/abc378_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部のマスから、深さ優先探索**

## 問題の要約

H×W のマスで、好きな空きマスから始めて、同じマスを2度通らずに、ちょうど K 回移動する方法は何通りですか。

- H, W ≤ 10、K ≤ 11

## 考え方

始まりは 100 通り、最初の移動は 4 通り、2回目からは、来たマスにもどれないので 3 通り以下です。全部で多くても `100 × 4 × 3^10` = 約2400万通りなので、**深さ優先探索**で全部数えられます。

通ったマスに印を付け、もどるときに印を消します。

まわりに壁を1列ずつ置いて、外に出たかの判定をなくすと、簡単で速くなります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 2 2
.#
..
```

出力
```text
2
```

左上から右下、右下から左上の2通りです。

## コード

```python
import sys


def main():
    H, W, K = map(int, input().split())
    w = W + 2
    S = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    free = [c == "." for c in S]
    steps = (1, -1, w, -w)

    def dfs(v, rest):
        if rest == 0:
            return 1
        free[v] = False
        total = 0
        for d in steps:
            if free[v + d]:
                total += dfs(v + d, rest - 1)
        free[v] = True
        return total

    print(sum(dfs(v, K) for v in range(len(S)) if free[v]))


main()
```

計算量：O(HW × 3^K)

## 間違えやすいところ

- もどるときに、印を消すのを忘れないようにします。

## 覚えておきたいこと

少ない回数の移動は、**全部の道を深さ優先探索**で数える。

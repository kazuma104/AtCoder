# ABC436 D - Teleport Maze

[問題ページ](https://atcoder.jp/contests/abc436/tasks/abc436_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ文字へのワープは、文字ごとに1回だけ**

## 問題の要約

迷路のマスは、空き、壁、英小文字（ワープ）のどれかです。上下左右へ1マス歩くか、同じ文字のどれかのマスへワープできます。左上から右下までの最小の行動回数を求めてください（できなければ −1）。

- H, W ≤ 1000

## 考え方

どの行動も1回なので、**幅優先探索**です。

ワープは、同じ文字のマスの組を全部調べると、多すぎます。でも、ある文字のマスに初めて着いたとき、その文字のほかのマスには、全部「+1 回」で行けます。後から同じ文字のマスに着いても、もっと早くなることはありません。だから、ワープは**文字ごとに1回だけ**行えば十分です。

マスは 100 万個です。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 4
.a#b
##.#
b.a.
```

出力
```text
3
```

(1,1) → (1,2) → ワープ (3,3) → (3,4) の 3 回です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    H, W = int(data[0]), int(data[1])
    w = W + 2
    S = "#" * w + "".join("#" + row + "#" for row in data[2:]) + "#" * w
    places = {}
    for v, c in enumerate(S):
        if c != "#" and c != ".":
            places.setdefault(c, []).append(v)
    dist = [-1] * len(S)
    start, goal = w + 1, H * w + W
    dist[start] = 0
    queue = [start]
    for v in queue:
        if v == goal:
            break
        d = dist[v] + 1
        for u in (v - 1, v + 1, v - w, v + w):
            if dist[u] < 0 and S[u] != "#":
                dist[u] = d
                queue.append(u)
        c = S[v]
        if c in places:
            for u in places.pop(c):  # 1 回使ったら取り除く
                if dist[u] < 0:
                    dist[u] = d
                    queue.append(u)
    print(dist[goal])


main()
```

計算量：O(H W)

## 間違えやすいところ

- ワープを毎回調べると、同じ文字が多いときに `(HW)²` 回になります。

## 覚えておきたいこと

「グループの中なら、どこへでも行ける」移動は、**グループごとに1回だけ**調べる。

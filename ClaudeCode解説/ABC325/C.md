# ABC325 C - Sensors

[問題ページ](https://atcoder.jp/contests/abc325/tasks/abc325_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながったセンサーをまとめて消していく**

## 問題の要約

H×W のマスのいくつかにセンサーがあります。上下左右ななめで隣り合うセンサーは、連動して1つになります。全部で何個になりますか。

- H, W ≤ 1000

## 考え方

「8方向でつながったかたまりの個数」を数える問題です。

まだ見ていないセンサーを見つけるたびに、個数を1増やし、そこからつながっているセンサーを全部、探索して「見た」ことにします。

Python では再帰が深くなると止まるので、**スタック**を使って探索します。見たセンサーは、表を書きかえて消しておくと、別の印がいりません。

## 小さい例で確認

入力
```text
5 6
.##...
...#..
....##
#.#...
..#...
```

出力
```text
3
```

ななめにつながった5個、左下の1個、縦の2個です。

## コード

```python
def main():
    H, W = map(int, input().split())
    S = [[False] * (W + 2)]  # まわりを空きマスで囲む
    for _ in range(H):
        S.append([False] + [c == "#" for c in input()] + [False])
    S.append([False] * (W + 2))
    count = 0
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            if S[i][j]:
                count += 1
                S[i][j] = False
                stack = [(i, j)]
                while stack:
                    x, y = stack.pop()
                    for a in (x - 1, x, x + 1):
                        for b in (y - 1, y, y + 1):
                            if S[a][b]:
                                S[a][b] = False
                                stack.append((a, b))
    print(count)


main()
```

計算量：O(HW)

## 間違えやすいところ

- ななめの隣も、つながっていると数えます。

## 覚えておきたいこと

かたまりの個数は、**見つけたら全部消す**探索で数える。

# ABC436 C - 2x2 Placing

[問題ページ](https://atcoder.jp/contests/abc436/tasks/abc436_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：置いたブロックの左上を集合で覚える**

## 問題の要約

N×N のマス目に、M 回、(R, C) を左上とする 2×2 のブロックを、ほかのブロックと重ならないときだけ置きます。最後に何個ありますか。

- N ≤ 10^9、M ≤ 2×10^5

## 考え方

2つのブロックが重なるのは、左上のマスが、縦も横も **1 以下**しか離れていないときです。

だから、置いたブロックの左上だけを集合に入れておき、新しいブロックを置く前に、まわりの `3 × 3 = 9` か所が集合にあるかを調べます。

## 小さい例で確認

入力
```text
5 4
1 1
2 2
3 1
2 3
```

出力
```text
3
```

(2, 2) だけが置けません。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
placed = set()
for _ in range(M):
    r, c = map(int, input().split())
    if all((r + i, c + j) not in placed for i in (-1, 0, 1) for j in (-1, 0, 1)):
        placed.add((r, c))
print(len(placed))
```

計算量：O(9 M)

## 間違えやすいところ

- 置けなかったブロックは、集合に入れません。

## 覚えておきたいこと

同じ形の物の重なりは、**基準のマス同士の離れ方**だけで決まる。

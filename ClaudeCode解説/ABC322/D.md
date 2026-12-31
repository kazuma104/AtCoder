# ABC322 D - Polyomino

[問題ページ](https://atcoder.jp/contests/abc322/tasks/abc322_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：置き方を全部、16ビットで表す**

## 問題の要約

4×4 のマスに、3つのポリオミノ（回転と平行移動はできるが、裏返しはできない）を、重ならず、はみ出さず、すきまなく敷き詰められるか判定してください。

## 考え方

1つのポリオミノの置き方は、回転が4通り、平行移動が縦横それぞれ −3〜3 の7通りずつで、多くても196通りです。

盤の16マスを、**16ビットの整数**で表します。それぞれの置き方で、はみ出さないものだけを集めます。

3つの置き方の組について、

- 重ならない：`a & b == 0`
- 全部を合わせると、16マス全部（65535）になる

を調べます。1つ目と2つ目を決めれば、3つ目は「残りのマス」と決まるので、集合の中にあるかを見るだけです。

## 小さい例で確認

入力
```text
....
###.
.#..
....
....
.###
.##.
....
..#.
.##.
.##.
.##.
```

出力
```text
Yes
```

公式の例と同じです。

## コード

```python
def placements(P):  # 置き方を 16 ビットの整数にしたもの
    result = set()
    for _ in range(4):
        P = ["".join(c) for c in zip(*P[::-1])]  # 90 度回す
        cells = [(i, j) for i in range(4) for j in range(4) if P[i][j] == "#"]
        for di in range(-3, 4):
            for dj in range(-3, 4):
                bits = 0
                for i, j in cells:
                    if not (0 <= i + di < 4 and 0 <= j + dj < 4):
                        break
                    bits |= 1 << (4 * (i + di) + j + dj)
                else:
                    result.add(bits)
    return result


A, B, C = (placements([input() for _ in range(4)]) for _ in range(3))
FULL = (1 << 16) - 1
ok = any(a & b == 0 and FULL ^ a ^ b in C for a in A for b in B)
print("Yes" if ok else "No")
```

計算量：O(196² + 196 × 16)

## 間違えやすいところ

- 裏返しは使えません。回転だけです。

## 覚えておきたいこと

小さい盤は、**ビットの整数**で表すと、重なりの判定が一瞬でできる。

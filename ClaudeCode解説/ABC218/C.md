# ABC218 C - Shapes

[問題ページ](https://atcoder.jp/contests/abc218/tasks/abc218_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左上にそろえてくらべる**

## 問題の要約

N×N のマス目に描かれた図形 S と T が、90度回転と平行移動で一致するか判定してください。

- N ≤ 200

## 考え方

**平行移動**は、図形を「左上にぴったり寄せた形」にそろえれば、気にしなくてよくなります。# のあるマスの座標から、一番小さい行と一番小さい列を引きます。

**回転**は4通りしかないので、S を90度ずつ回しながら、そろえた形が T と同じになるかを調べます。

90度回転は、`zip(*S[::-1])` で簡単にできます（上下を逆にしてから、縦と横を入れ替える）。

## 小さい例で確認

入力
```text
2
#.
##
##
#.
```

出力
```text
Yes
```

S を90度回すと T になります。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
T = [input() for _ in range(N)]


def shape(grid):
    cells = [(i, j) for i in range(N) for j in range(N) if grid[i][j] == "#"]
    top = min(i for i, j in cells)
    left = min(j for i, j in cells)
    return {(i - top, j - left) for i, j in cells}


goal = shape(T)
answer = "No"
for _ in range(4):
    if shape(S) == goal:
        answer = "Yes"
    S = list(zip(*S[::-1]))  # 90度回転
print(answer)
```

計算量：O(N²)

## 間違えやすいところ

- 裏返し（鏡に映した形）は、一致に含めません。

## 覚えておきたいこと

位置を気にしない比較は、**左上にそろえてから**くらべる。

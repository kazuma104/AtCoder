# ABC167 F - Bracket Sequencing

[問題ページ](https://atcoder.jp/contests/abc167/tasks/abc167_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：高さで並べ替える**

## 問題の要約

`(` と `)` からなる N 個の文字列を、好きな順に全部つなげて、正しい括弧の列にできるか判定してください。

- 長さの合計 ≤ 10^6

## 考え方

### 文字列の特徴を2つの数にする

`(` を +1、`)` を −1 として、高さを考えます。文字列ごとに、

- `low`：途中で一番低くなる高さ（0 以下）
- `end`：最後の高さ

の2つだけが関係します。

正しい括弧の列になる条件は、「途中で高さがマイナスにならない」「最後が 0」です。

### 並べる順番

- `end` が **0 以上**のもの：先に置く。その中では、`low` が大きい（あまり下がらない）ものから
- `end` が**マイナス**のもの：後に置く。これは、右から逆向きに見ると「上がる文字列」と同じです。逆向きの下がり方は `end − low` なので、`end − low` が**大きい**ものから

この順に並べて、高さがマイナスにならず、最後が 0 なら `Yes` です。

## 小さい例で確認

入力
```text
2
)
(()
```

出力
```text
Yes
```

(() と ) の順につなげて (()) です。

## コード

```python
import sys

N, *S = sys.stdin.read().split()

up, down = [], []
for s in S:
    height = low = 0
    for c in s:
        height += 1 if c == "(" else -1
        low = min(low, height)
    if height >= 0:
        up.append((low, height))
    else:
        down.append((low, height))

up.sort(key=lambda p: -p[0])
down.sort(key=lambda p: -(p[1] - p[0]))

height = 0
ok = True
for low, end in up + down:
    if height + low < 0:
        ok = False
        break
    height += end
print("Yes" if ok and height == 0 else "No")
```

計算量：O(文字数の合計 + N log N)

## 間違えやすいところ

- 最後の高さだけで並べ替えると、途中でマイナスになる場合を見逃します。

## 覚えておきたいこと

括弧の問題は、**高さのグラフ**と「一番低い所」で考える。

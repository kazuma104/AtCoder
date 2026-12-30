# ABC389 C - Snake Queue

[問題ページ](https://atcoder.jp/contests/abc389/tasks/abc389_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：座標を減らさずに、累積和で答える**

## 問題の要約

待ち行列に、「長さ l のヘビを後ろに加える」「先頭のヘビが抜ける（残りは前につめる）」「前から k 番目のヘビの頭の座標を答える」を Q 回行ってください。

- Q ≤ 3×10^5

## 考え方

先頭が抜けるたびに、全部の座標を減らすのは大変です。そこで、**減らさない座標**を配列に入れていきます。

`head[i]` = i 番目に加えたヘビの頭の、つめないときの座標（前のヘビの長さの合計）

先頭が何番目か（`first`）だけを持てば、k 番目のヘビの頭は、

```
head[first + k − 1] − head[first]
```

です。抜けるときは、first を1増やすだけです。

## 小さい例で確認

入力
```text
7
1 5
1 7
3 2
1 3
1 4
2
3 3
```

出力
```text
5
10
```

2回目は、7, 3, 4 が並んでいて、3番目の頭は 10 です。

## コード

```python
import sys
input = sys.stdin.readline

head = [0]  # 次に加えるヘビの頭の座標も、最後に入れておく
first = 0
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        head.append(head[-1] + q[1])
    elif q[0] == 2:
        first += 1
    else:
        print(head[first + q[1] - 1] - head[first])
```

計算量：O(Q)

## 間違えやすいところ

- 「全部から m を引く」を毎回行うと、Q² 回になります。

## 覚えておきたいこと

全体がずれるときは、**基準（先頭の座標）との差**で答える。

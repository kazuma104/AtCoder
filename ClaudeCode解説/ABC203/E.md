# ABC203 E - White Pawn

[問題ページ](https://atcoder.jp/contests/abc203/tasks/abc203_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変わる列だけ更新する**

## 問題の要約

白いポーンが (0, N) から下へ進みます。まっすぐ下は黒のポーンがなければ、斜め下は黒のポーンがあれば進めます。一番下の行で、行ける列は何個ありますか。

- N ≤ 10^9、黒のポーン ≤ 2×10^5

## 考え方

「今の行で、いられる列の集合」を持って、上から順に進みます。

黒のポーンがない行では、集合は変わりません。だから、**黒のポーンのある行だけ**を見ればよいです。

黒のポーンが (x, y) にあるとき、次の行で y 列にいられるのは、前の行で y−1 か y+1 にいられたときだけです（まっすぐは進めない）。

- どちらかにいられた → y を集合に入れる
- どちらにもいられない → y を集合から取り除く

同じ行にポーンがいくつもあるときは、**前の行の集合**で全部判定してから、まとめて更新します。

## 小さい例で確認

入力
```text
2 2
1 1
1 2
```

出力
```text
1
```

真下の (1,2) には進めませんが、斜めの (1,1) には進めます。その後はまっすぐ下りるので1個です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
rows = {}
for _ in range(M):
    x, y = map(int, input().split())
    rows.setdefault(x, []).append(y)

can = {N}
for x in sorted(rows):
    add = []
    remove = []
    for y in rows[x]:
        if y - 1 in can or y + 1 in can:
            add.append(y)
        else:
            remove.append(y)
    can.difference_update(remove)
    can.update(add)
print(len(can))
```

計算量：O(M log M)

## 間違えやすいところ

- 1つずつすぐに更新すると、同じ行の次の判定が間違うことがあります。

## 覚えておきたいこと

ほとんど変わらないものは、**変わる所だけ**を更新する。

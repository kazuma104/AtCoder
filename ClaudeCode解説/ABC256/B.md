# ABC256 B - Batters

[問題ページ](https://atcoder.jp/contests/abc256/tasks/abc256_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろの合計が4以上か**

## 問題の要約

マス 0〜3 があります。N 回、「マス 0 に駒を置き、全部の駒を A_i 進める。4 以上になった駒は取り除いて得点に数える」を行います。最後の得点を求めてください。

- N ≤ 100

## 考え方

駒の場所のリストを持ち、書かれた通りに動かします。

## 小さい例で確認

入力
```text
4
1 1 3 2
```

出力
```text
3
```

1, 2, 3 番目の駒が 4 以上まで進みます。

## コード

```python
N = int(input())
pos = []
P = 0
for a in map(int, input().split()):
    pos.append(0)
    pos = [p + a for p in pos]
    P += sum(p >= 4 for p in pos)
    pos = [p for p in pos if p < 4]
print(P)
```

計算量：O(N)

## 間違えやすいところ

- 新しく置いた駒も、その回に動かします。

## 覚えておきたいこと

問題の通りに動かすときは、**順番を守る**（置く → 動かす → 取り除く）。

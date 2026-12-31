# ABC264 G - String Fair

[問題ページ](https://atcoder.jp/contests/abc264/tasks/abc264_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の2文字を頂点にした最長の道**

## 問題の要約

長さ3以下の文字列 T_i に点数 P_i が付いています。文字列 S の点数は、S の中に T_i が出てくる回数 × P_i の合計です。S を自由に決めたときの最大の点数を求めてください（いくらでも大きくできるなら Infinity）。

- N ≤ 18278

## 考え方

S の後ろに1文字 c を付けると、新しく出てくるのは、最後が c の「1文字」「2文字」「3文字」だけです。これは、**最後の2文字と c** で決まります。

だから、「最後の2文字」を頂点（26² = 676個）、「1文字付けること」を辺（点数が重み）としたグラフで、**重みの合計が最大の道**を求めます。

### ベルマン・フォード法

重みにマイナスもあり、輪もあるので、**ベルマン・フォード法**を使います。全部の頂点から始めて、最大の値を何度も更新します。

- 676回以内に更新が止まれば、それが最大
- 止まらなければ、合計がプラスの輪があるので、いくらでも大きくできる（Infinity）

numpy を使えば、1回の更新（26³ 本の辺）はとても速いです。1文字だけの S も、忘れずにくらべます。

## 小さい例で確認

入力
```text
3
a -1
ab 5
ba -10
```

出力
```text
Infinity
```

abcabcabc… と続けると、abc 1つごとに −1 + 5 = 4 点ずつ増えます。

## コード

```python
import numpy as np

N = int(input())
one = np.zeros(26, dtype=np.int64)
two = np.zeros((26, 26), dtype=np.int64)
three = np.zeros((26, 26, 26), dtype=np.int64)
tables = [None, one, two, three]
for _ in range(N):
    t, p = input().split()
    tables[len(t)][tuple(ord(c) - 97 for c in t)] = int(p)

ans = int(one.max())
dp = one[:, None] + one[None, :] + two  # 2 文字の文字列 ab の点数
gain = one + two[None, :, :] + three  # ab の後ろに c を付けたときの点数
infinite = True
for _ in range(26 * 26 + 1):
    new = np.maximum(dp, (dp[:, :, None] + gain).max(axis=0))  # 最後の 2 文字が bc
    if (new == dp).all():
        infinite = False
        break
    dp = new
print("Infinity" if infinite else max(ans, int(dp.max())))
```

計算量：O(26² × 26³)（numpy でまとめて計算）

## 間違えやすいところ

- S は空ではいけないので、答えがマイナスになることもあります。

## 覚えておきたいこと

「最後の k 文字」だけが次に関係するなら、それを**頂点にしたグラフ**の道にする。

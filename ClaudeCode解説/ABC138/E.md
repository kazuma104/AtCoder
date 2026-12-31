# ABC138 E - Strings of Impurity

[問題ページ](https://atcoder.jp/contests/abc138/tasks/abc138_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二分探索で次の文字を探す**

## 問題の要約

s を非常に多くの回数つなげた文字列があります。その先頭 i 文字の中に t が部分列（とびとびでもよい）として含まれる最小の i を求めてください。なければ −1 です。

- 長さ ≤ 10^5

## 考え方

t の文字を前から順に、**できるだけ早い位置**で見つけていきます。

文字ごとに、s の中で現れる位置を小さい順に並べておきます。今の位置より後にある最初の位置は、二分探索ですぐに分かります。

後ろになければ、s の次の繰り返しに進み、その文字の最初の位置を使います。

t の文字が s に1つもなければ −1 です。

## 小さい例で確認

入力
```text
abc
cab
```

出力
```text
5
```

c は3文字目。次の繰り返しで a が4文字目、b が5文字目です。

## コード

```python
from bisect import bisect_right

s = input()
t = input()
positions = {c: [] for c in set(s)}
for i, c in enumerate(s):
    positions[c].append(i)

if not set(t) <= set(s):
    print(-1)
else:
    loops = 0  # s を使い切った回数
    now = -1  # 今の s の中での位置
    for c in t:
        p = positions[c]
        k = bisect_right(p, now)
        if k == len(p):  # 次の繰り返しへ
            loops += 1
            k = 0
        now = p[k]
    print(loops * len(s) + now + 1)
```

計算量：O(|s| + |t| log |s|)

## 間違えやすいところ

- 1文字ずつ s をたどると、最悪で |s|×|t| 回かかります。

## 覚えておきたいこと

「次に現れる位置」は、**文字ごとの位置リスト + 二分探索**。

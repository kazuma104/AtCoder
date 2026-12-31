# ABC134 E - Sequence Decomposing

[問題ページ](https://atcoder.jp/contests/abc134/tasks/abc134_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：貪欲法 + 二分探索**

## 問題の要約

数列に色を塗ります。同じ色の数は、左から右へ必ず大きくなっていなければいけません。使う色の最小の数を求めてください。

- N ≤ 10^5

## 考え方

左から順に、それぞれの色の「最後に塗った数」を持っておきます。

新しい数 a を塗れるのは、最後の数が **a より小さい**色です。複数あれば、その中で**最後の数が一番大きい**色を選びます。小さいものを残した方が、後の数を塗りやすいからです。

塗れる色がなければ、新しい色を増やします。

最後の数を大きい順に並べておくと、a で置き換えても大きい順のままなので、二分探索で選べます。Python の `bisect` は小さい順のリストで使うので、**符号を変えて**入れます。

## 小さい例で確認

入力
```text
5
2
1
4
5
3
```

出力
```text
2
```

2,4,5 と 1,3 の2色です。

## コード

```python
import sys
from bisect import bisect_right
input = sys.stdin.readline

N = int(input())
last = []  # 色ごとの、最後の数の符号を変えたもの（小さい順）
for _ in range(N):
    a = -int(input())
    i = bisect_right(last, a)  # 最後の数が a より小さい色のうち、一番大きいもの
    if i == len(last):
        last.append(a)
    else:
        last[i] = a
print(len(last))
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ数は同じ色にできません。`bisect_left` ではなく `bisect_right` を使います。

## 覚えておきたいこと

グループに分けるときは、**ぎりぎり入る所**に入れる。

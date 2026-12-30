# ABC482 C - Band Count

[問題ページ](https://atcoder.jp/contests/abc482/tasks/abc482_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列を別々に並べて、二分探索**

## 問題の要約

広いマス目に N 個の駒があります。「u〜d 行目の駒の個数」か「l〜r 列目の駒の個数」を答える質問に、Q 回答えてください。

- N, Q ≤ 3×10^5、H, W ≤ 10^9

## 考え方

行の質問では、駒の列の番号は関係ありません。列の質問では、行の番号は関係ありません。だから、**行の番号だけのリスト**と、**列の番号だけのリスト**を、別々に小さい順に並べておきます。

「u 以上 d 以下の個数」は、二分探索で、

```
（d 以下の個数） − （u より小さいものの個数）
```

と求まります。

## 小さい例で確認

入力
```text
5 5 3 2
1 2
3 2
3 5
1 2 3
2 1 2
```

出力
```text
2
2
```

2〜3 行目には 2 個、1〜2 列目にも 2 個あります。

## コード

```python
import sys
from bisect import bisect_left, bisect_right

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[2], data[3]
p = 4 + 2 * N
rows = sorted(data[4:p:2])
columns = sorted(data[5:p:2])
out = []
for i in range(p, p + 3 * Q, 3):
    line = rows if data[i] == 1 else columns
    out.append(bisect_right(line, data[i + 2]) - bisect_left(line, data[i + 1]))
print("\n".join(map(str, out)))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- H, W が大きいので、行ごとの個数の配列は作れません。

## 覚えておきたいこと

範囲の個数は、**並べて二分探索を2回**。

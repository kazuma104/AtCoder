# ABC483 E - Typo Pairs

[問題ページ](https://atcoder.jp/contests/abc483/tasks/abc483_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2か所をかくして、同じになる組を数える**

## 問題の要約

長さ M の文字列が N 個あります。ハミング距離（違う文字の場所の数）が 2 以下の組の個数を求めてください。

- N ≤ 2×10^5、M ≤ 6

## 考え方

距離がちょうど 0, 1, 2 の組の個数を c0, c1, c2 とします。

いくつかの場所を**かくして**、残りが同じ組を数えます。

- かくさない：`c0` が求まる
- 1か所をかくす（M 通りの合計）：距離 1 の組は、違う場所をかくしたとき 1 回だけ、距離 0 の組は M 回数えられる。`c1 + M × c0`
- 2か所をかくす（全部の合計）：距離 2 の組は 1 回、距離 1 の組は M − 1 回、距離 0 の組は `M (M−1) ÷ 2` 回

順に引き算すれば、c0, c1, c2 が求まります。

「残りが同じ組」は、文字列を 26 進数の整数にし、かくす場所を 0 にして、numpy で並べ替え、同じ値の個数を数えます。かくし方は最大で 22 通りです。

## 小さい例で確認

入力
```text
4 3
abc
abd
xyc
abc
```

出力
```text
5
```

全部の 6 組のうち、abd と xyc だけが距離 3 です。

## コード

```python
import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N, M = int(data[0]), int(data[1])
    S = np.frombuffer(b"".join(data[2:]), dtype=np.uint8).reshape(N, M).astype(np.int64) - 97
    parts = [S[:, i] * 26**i for i in range(M)]
    whole = sum(parts)

    def pairs(code):  # 同じ値の組の個数
        code = np.sort(code)
        ends = np.flatnonzero(np.append(code[1:] != code[:-1], True))
        size = np.diff(np.append(-1, ends))
        return int((size * (size - 1) // 2).sum())

    c0 = pairs(whole)
    c1 = sum(pairs(whole - p) for p in parts) - M * c0
    c2 = sum(pairs(whole - parts[i] - parts[j]) for i in range(M) for j in range(i))
    c2 -= (M - 1) * c1 + M * (M - 1) // 2 * c0
    print(c0 + c1 + c2)


main()
```

計算量：O(M² N log N)

## 間違えやすいところ

- 同じ文字列（距離 0）が何個もあることがあります。

## 覚えておきたいこと

「違いが k か所以下」は、**k か所をかくして同じになる**ことで数え、重なりを引く。

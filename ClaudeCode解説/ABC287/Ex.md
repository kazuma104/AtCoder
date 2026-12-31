# ABC287 Ex - Directed Graph and Query

[問題ページ](https://atcoder.jp/contests/abc287/tasks/abc287_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：通れる頂点を小さい番号から増やす**

## 問題の要約

N 頂点の有向グラフで、道のコストは「通る頂点の番号の最大値（両端も含む）」です。Q 個の (s, t) について、コストの最小値を答えてください（行けなければ −1）。

- N ≤ 2000、M ≤ N(N−1)、Q ≤ 10^4

## 考え方

途中で通ってよい頂点を、番号 1, 2, 3, … と順に増やしていきます。k まで通ってよくなったときに、初めて s から t へ行けるようになったら、答えは `max(k, s, t)` です。

これは**ワーシャル・フロイド法**の順番と同じです。「行けるかどうか」だけなら、

```
i から k へ行けるなら、i から行ける場所 ← i から行ける場所 または k から行ける場所
```

と更新します。

普通に計算すると `N³` = 80億回ですが、「行ける場所の集合」を**ビット**で表すと、64個分を1回で計算できます。numpy の 64 ビット整数で、行をまとめて OR します。

質問は、まだ答えの決まっていないものだけを、k ごとに調べます。

## 小さい例で確認

入力
```text
3 3
3 2
2 1
1 3
2
2 3
2 1
```

出力
```text
3
2
```

2 → 1 → 3 と、2 → 1 です。

## コード

```python
import sys
import numpy as np

data = np.fromstring(sys.stdin.read(), dtype=np.int64, sep=" ")
N, M = int(data[0]), int(data[1])
edges = data[2:2 + 2 * M].reshape(M, 2) - 1
queries = data[3 + 2 * M:].reshape(-1, 2) - 1
words = N // 64 + 1
bits = np.zeros((N, words * 64), dtype=np.uint8)
bits[edges[:, 0], edges[:, 1]] = 1
bits[np.arange(N), np.arange(N)] = 1
# 64 個ずつ 1 つの整数にまとめる
reach = np.packbits(bits, axis=1, bitorder="little").view(np.uint64)


def connected(i, j):  # i から j へ行けるか（配列で）
    return (reach[i, j // 64] >> (j % 64).astype(np.uint64)) & np.uint64(1) == 1


s, t = queries[:, 0], queries[:, 1]
ends = np.maximum(s, t) + 1
ans = np.where(connected(s, t), ends, -1)
rest = np.nonzero(ans < 0)[0]
everyone = np.arange(N)
for k in range(N):
    rows = connected(everyone, np.full(N, k))
    reach[rows] |= reach[k]
    if len(rest):
        ok = connected(s[rest], t[rest])
        done = rest[ok]
        ans[done] = np.maximum(ends[done], k + 1)
        rest = rest[~ok]
print("\n".join(map(str, ans.tolist())))
```

計算量：O(N³ ÷ 64 + NQ)

## 間違えやすいところ

- s や t の番号が、途中の頂点より大きいこともあります。

## 覚えておきたいこと

「最大の番号を小さく」は、**使える頂点を小さい順に増やす**。行けるかどうかはビットでまとめる。

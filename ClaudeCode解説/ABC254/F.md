# ABC254 F - Rectangle GCD

[問題ページ](https://atcoder.jp/contests/abc254/tasks/abc254_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：差の最大公約数にする**

## 問題の要約

N×N のマス (i, j) に `A_i + B_j` が書かれています。長方形の範囲の全部の数の最大公約数を答えてください（質問は Q 個）。

- N, Q ≤ 2×10^5

## 考え方

最大公約数には、`gcd(x, y) = gcd(x, y − x)` という性質があります。

範囲の左上の数を基準にして、差をとっていくと、必要なのは次の3つだけになります。

- 左上の数 `A_{h1} + B_{w1}`
- 縦の隣同士の差 `A_{i+1} − A_i`（h1 ≤ i < h2）の最大公約数
- 横の隣同士の差 `B_{j+1} − B_j`（w1 ≤ j < w2）の最大公約数

### 区間の最大公約数

**スパーステーブル**（長さ 1, 2, 4, 8, … の区間の答えを全部用意した表）を使います。どの区間も、重なってもよい2つの「長さが2のべき」の区間で表せます。gcd は重なっても値が変わらないので、これで正しいです。numpy の `np.gcd` でまとめて計算します。

## 小さい例で確認

入力
```text
2 2
2 4
1 3
1 2 1 2
2 2 1 1
```

出力
```text
1
5
```

マスは 3 5 / 5 7 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, Q = int(data[0]), int(data[1])
A = data[2:2 + N]
B = data[2 + N:2 + 2 * N]
queries = data[2 + 2 * N:].reshape(Q, 4) - 1


def range_gcd(X, l, r):  # 差の l 〜 r-1 番目の最大公約数（全部の質問をまとめて）
    now = np.abs(np.diff(X, append=X[-1]))  # 長さ 1 の区間
    result = np.zeros(Q, dtype=np.int64)
    length = r - l
    size = 1
    while size <= N:
        # 長さが size 以上 2*size 未満の質問に答える
        target = np.nonzero((length >= size) & (length < 2 * size))[0]
        result[target] = np.gcd(now[l[target]], now[r[target] - size])
        if 2 * size > N:
            break
        now = np.gcd(now[:-size], now[size:])
        size *= 2
    return result


h1, h2, w1, w2 = queries.T
ans = A[h1] + B[w1]
ans = np.gcd(ans, range_gcd(A, h1, h2))
ans = np.gcd(ans, range_gcd(B, w1, w2))
print("\n".join(map(str, ans.tolist())))
```

計算量：O((N log N + Q) × gcd の計算)

## 間違えやすいところ

- h1 = h2 のときは、縦の差は1つもありません（gcd は 0 として、影響しない）。

## 覚えておきたいこと

足し算の形の最大公約数は、**隣同士の差**に直すと行と列が分かれる。

# ABC425 G - Sum of Min of XOR

[問題ページ](https://atcoder.jp/contests/abc425/tasks/abc425_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：トライ木の部分ごとに、全部の x の合計を求めておく**

## 問題の要約

数列 A と M があります。x = 0〜M−1 について、`x XOR A_i` の最小を求め、全部足してください。

- N ≤ 2×10^5、M ≤ 10^9、A_i ≤ 10^9

## 考え方

### 上の桁から見る

A を2進数で見て、上の桁から木（**トライ木**）にします。x に対する XOR の最小は、上の桁から、できるだけ同じ桁の方へ進めば求まります。

### 下の b 桁が自由なとき

上の桁がある値 p に決まった A の集まりについて、「下の b 桁の x、`2^b` 通り全部の、最小の合計」を `g_b[p]` とします。

- p の下に、次の桁が 0 のものと 1 のものの両方がある：x の桁に合わせて進めるので、`g_b[p] = g_{b−1}[2p] + g_{b−1}[2p + 1]`
- 片方だけ：半分の x では、桁が合わず `2^{b−1}` が加わる。`g_b[p] = 2 × g_{b−1}[片方] + 2^{b−1} × 2^{b−1}`

### x < M

M の、1 の桁ごとに、「その桁を 0 に変えて、下の桁は自由」という範囲に分けます。範囲は 30 個以下です。それぞれで、上の桁について一番近い p へ進み、`（上の桁の XOR）× 2^b` 個分と `g_b[p]` を足します。

桁ごとの p の一覧を、並べた配列で持ち、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2 5
1 6
```

出力
```text
8
```

x = 0〜4 の最小は 1, 0, 3, 2, 2 で、合計は 8 です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
A = np.unique(np.array(input().split(), dtype=np.int64))
B = 30
prefix = [A]
g = [np.zeros(len(A), dtype=np.int64)]
for b in range(1, B + 1):
    p, value = prefix[-1], g[-1]
    first = np.flatnonzero(np.concatenate(([True], p[1:] >> 1 != p[:-1] >> 1)))
    size = np.diff(np.concatenate((first, [len(p)])))
    total = np.add.reduceat(value, first)
    half = 1 << (b - 1)
    prefix.append(p[first] >> 1)
    g.append(np.where(size == 2, total, 2 * total + half * half))
ans = 0
for b in range(B):
    if M >> b & 1:
        x = (M >> b) ^ 1  # 上の桁（この桁を 0 にしたもの）
        # 上の桁について、一番近い p を探す
        p = 0
        for c in range(B - 1, b - 1, -1):
            want = 2 * p + (x >> (c - b) & 1)
            k = int(np.searchsorted(prefix[c], want))
            if k < len(prefix[c]) and prefix[c][k] == want:
                p = want
            else:
                p = want ^ 1
        k = int(np.searchsorted(prefix[b], p))
        ans += (x ^ p) * (1 << b) * (1 << b) + int(g[b][k])
print(ans)
```

計算量：O(30 (N + 30 log N))

## 間違えやすいところ

- `2^b` 個の x の全部に、上の桁の XOR が `2^b` 倍で加わるので、`2^b × 2^b` を掛けます。

## 覚えておきたいこと

x の範囲は、**「上の桁が決まり、下の桁が自由」な範囲**に分ける。自由な部分の合計は、先に木の上で求めておく。

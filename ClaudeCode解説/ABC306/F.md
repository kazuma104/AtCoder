# ABC306 F - Merge Sets

[問題ページ](https://atcoder.jp/contests/abc306/tasks/abc306_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：自分の中の順位と、相手の中の順位に分ける**

## 問題の要約

M 個ずつの数の集合が N 個あります（数は全部違う）。集合 A と B を合わせて並べたときの、A の数の順位の合計を f(A, B) とします。`i < j` の全部の組について、f(S_i, S_j) を合計してください。

- N ≤ 10^4、M ≤ 100

## 考え方

合わせた後の順位は、

```
（自分の集合の中での順位） + （相手の集合の中で、自分より小さい数の個数）
```

です。

### 1つ目

どの組でも、`1 + 2 + … + M` なので、`N(N − 1)/2 × M(M + 1)/2` です。

### 2つ目

全体で、「`i < j` で、S_i の数 a より S_j の数 b が小さい」という (a, b) の組の個数です。

全部の数（100万個）を小さい順に並べて、集合の番号の列を作ると、これは「大きい番号が、小さい番号より**前**にある組」の個数、つまり**転倒数**です。

### 転倒数を速く求める

番号を2進数で見て、上のビットから順に分けていきます。上のビットが同じグループの中で、「1 が 0 より前にある組」を累積和で数え、その後、0 と 1 に（順番を保って）分けます。番号は 14 ビット以下なので、14回で終わります。numpy でまとめて計算できます。

## 小さい例で確認

入力
```text
3 2
2 1
4 6
3 5
```

出力
```text
12
```

f(S1,S2) = 3、f(S1,S3) = 3、f(S2,S3) = 2 + 4 = 6 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = data[:2].tolist()
order = np.argsort(data[2:], kind="stable")
row = (order // M).astype(np.int16)  # 小さい順に見たときの、集合の番号
ans = N * (N - 1) // 2 * (M * (M + 1) // 2)
for b in range(13, -1, -1):
    # row は、b+1 より上のビットの順に並んでいる
    group = row >> (b + 1)
    bit = (row >> b) & 1
    ones = np.concatenate([[0], np.cumsum(bit, dtype=np.int64)])
    start = np.flatnonzero(np.r_[True, group[1:] != group[:-1]])
    size = np.diff(np.r_[start, len(row)])
    before = ones[:-1] - np.repeat(ones[start], size)  # 同じグループで前にある 1 の個数
    ans += int(before[bit == 0].sum())
    row = row[np.argsort(row >> b, kind="stable")]
print(ans)
```

計算量：O(NM log(NM))

## 間違えやすいところ

- 同じ集合の中の数同士は、2つ目では数えません（番号が同じなので、転倒にならない）。

## 覚えておきたいこと

「合わせたときの順位」は、**自分の中 + 相手の中**に分ける。大小の組の数は転倒数。

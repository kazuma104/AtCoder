# ABC272 F - Two Strings

[問題ページ](https://atcoder.jp/contests/abc272/tasks/abc272_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：回した文字列を、2倍ずつの長さで順位付けする**

## 問題の要約

長さ N の文字列 S と T があります。S を i 文字回したものが、T を j 文字回したものより辞書順で小さいか同じになる組 (i, j) の個数を求めてください。

- N ≤ 2×10^5

## 考え方

S の回し方 N 通りと、T の回し方 N 通りの、合わせて 2N 個の文字列に、辞書順の**順位**を付けられればよいです。

### ダブリングで順位を付ける

「最初の 1 文字だけで付けた順位」から始めて、2文字、4文字、8文字、… と、くらべる長さを**2倍ずつ**伸ばします。

場所 i から始まる 2L 文字の順位は、

```
(i から L 文字の順位, i + L から L 文字の順位)
```

の組をくらべれば決まります。文字列は輪になっているので、場所は N で割った余りで考えます。L が N 以上になれば終わりです。

### 数える

S の順位を小さい順に並べておき、T のそれぞれの順位について、それ以下のものの個数を二分探索で数えます。

## 小さい例で確認

入力
```text
3
adb
cab
```

出力
```text
4
```

S は adb, dba, bad、T は cab, abc, bca です。

## コード

```python
import numpy as np

N = int(input())
S = input()
T = input()
rank = np.frombuffer((S + T).encode(), dtype=np.uint8).astype(np.int64)
index = np.arange(N)
length = 1
while length < N:
    # length 文字先の順位（S と T のそれぞれの中で回す）
    ahead = (index + length) % N
    second = np.concatenate([rank[:N][ahead], rank[N:][ahead]])
    key = rank * (2 * N + 256) + second
    # 同じ値には同じ番号を付ける
    order = np.argsort(key, kind="stable")
    ordered = key[order]
    new = np.empty(2 * N, dtype=np.int64)
    new[order] = np.concatenate([[0], np.cumsum(ordered[1:] != ordered[:-1])])
    rank = new
    length *= 2
s_rank = np.sort(rank[:N])
print(int(np.searchsorted(s_rank, rank[N:], side="right").sum()))
```

計算量：O(N log² N)

## 間違えやすいところ

- 同じ文字列には、必ず同じ順位を付けます（同じ場合も数えるため）。

## 覚えておきたいこと

長い文字列の順位は、**2倍ずつの長さ**で、2つの順位の組をくらべていく。

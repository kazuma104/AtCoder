# ABC280 Ex - Substring Sort

[問題ページ](https://atcoder.jp/contests/abc280/tasks/abc280_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：接尾辞の順に、部分文字列をまとめて並べる**

## 問題の要約

N 個の文字列の全部の部分文字列（場所が違えば別に数える）を辞書順に並べたとき、x 番目のものを、どの文字列の何文字目から何文字目までか、Q 個の x について答えてください。

- 長さの合計 ≤ 10^5、Q ≤ 2×10^5

## 考え方

### 接尾辞を並べる

全部の文字列の、全部の接尾辞（ある場所から最後まで）を辞書順に並べます。部分文字列は、どれかの接尾辞の**先頭の部分**です。

i 番目の接尾辞の長さを `len[i]`、1つ前の接尾辞と同じ先頭の長さを `lcp[i]` とすると、i 番目で新しく出てくる部分文字列は、長さ `lcp[i] + 1 〜 len[i]` のものです。これを順に並べると、違う部分文字列が**辞書順に**全部出てきます。

### 何回出てくるか

長さ l の部分文字列が出てくる回数は、i 番目から後ろで、先頭 l 文字が同じ接尾辞が続く個数です。これは「i より後で、`lcp[k] < l` となる最初の k」で決まります。

接尾辞を**後ろから順に**見て、スタックで lcp を管理すると、「長さが a+1〜b のものは、c 回ずつ出てくる」というまとまりが、全部で `2 × 長さの合計` 個以下にまとまります。

### 質問に答える

まとまりの個数 `(b − a) × c` の累積和を作り、二分探索で x がどのまとまりにあるかを探します。長さは `a + 1 + (残り ÷ c)` です。場所は、i 番目の接尾辞の始まりを答えればよいです。

接尾辞の並べ替えは、くらべる長さを2倍ずつ伸ばす方法（ABC272 F と同じ）です。

## 小さい例で確認

入力
```text
2
ab
a
4
1 2 3 4
```

出力
```text
2 1 1
2 1 1
1 1 2
1 2 2
```

a, a, ab, b の順です（1番目と2番目は、どちらの文字列の a を答えてもよい）。

## コード

```python
import sys
from bisect import bisect_right
import numpy as np


def suffix_array(codes):
    n = len(codes)
    rank = codes.astype(np.int64)
    length = 1
    while True:
        second = np.zeros(n, dtype=np.int64)
        if length < n:
            second[:-length] = rank[length:] + 1
        key = rank * (n + 200) + second
        order = np.argsort(key, kind="stable")
        ordered = key[order]
        rank = np.empty(n, dtype=np.int64)
        rank[order] = np.concatenate([[0], np.cumsum(ordered[1:] != ordered[:-1])])
        if rank.max() == n - 1:
            return order.tolist(), rank.tolist()
        length *= 2


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = data[1:1 + N]
    X = map(int, data[2 + N:])
    text = "!".join(S) + "!"  # 「!」はどの英小文字より小さい
    n = len(text)
    word = []  # どの文字列か
    first = []  # その文字列の始まりの場所
    rest = []  # その文字列の最後までの長さ
    for k, s in enumerate(S, 1):
        begin = len(word)
        word += [k] * (len(s) + 1)
        first += [begin] * (len(s) + 1)
        rest += range(len(s), -1, -1)
    order, rank = suffix_array(np.frombuffer(text.encode(), dtype=np.uint8))

    # 1 つ前の接尾辞と同じ先頭の長さ（文字列の終わりで止める）
    lcp = [0] * n
    h = 0
    for i in range(n):
        if rank[i] == 0:
            h = 0
            continue
        j = order[rank[i] - 1]
        limit = min(rest[i], rest[j])
        while h < limit and text[i + h] == text[j + h]:
            h += 1
        h = min(h, limit)
        lcp[rank[i]] = h
        if h > 0:
            h -= 1

    # 後ろから、（長さの下、回数、始まりの場所、個数）のまとまりを作る
    blocks = []
    stack = [(-1, n)]  # (lcp の値, 番号)
    for i in range(n - 1, -1, -1):
        high = rest[order[i]]
        low_limit = lcp[i]
        while high > low_limit:
            value, k = stack[-1]
            low = max(value, low_limit)
            if low < high:
                blocks.append((low, k - i, order[i], (high - low) * (k - i)))
                high = low
            if value >= low_limit:
                stack.pop()
        while stack[-1][0] >= low_limit:
            stack.pop()
        stack.append((low_limit, i))
    blocks.reverse()
    total = [0]
    for block in blocks:
        total.append(total[-1] + block[3])
    out = []
    for x in X:
        b = bisect_right(total, x - 1) - 1
        low, count, place, _ = blocks[b]
        length = low + 1 + (x - 1 - total[b]) // count
        L = place - first[place] + 1
        out.append(f"{word[place]} {L} {L + length - 1}")
    print("\n".join(out))


main()
```

計算量：O(L log² L + Q log L)（L は長さの合計）

## 間違えやすいところ

- 別の文字列にまたがる部分は使えません。同じ長さは、文字列の終わりで止めます。

## 覚えておきたいこと

全部の部分文字列は、**並べた接尾辞の先頭の部分**として、順番に並べられる。

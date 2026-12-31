# ABC427 G - Takahashi's Expectation 2

[問題ページ](https://atcoder.jp/contests/abc427/tasks/abc427_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：がっかりする回数の、境目だけを持つ**

## 問題の要約

プレゼントの価値 P がテンション以上なら A 上がり、小さければ B 下がります。「最後にプレゼントを1つ加える」「最初のテンションが X のときの、最後のテンションを答える」を Q 回行ってください。

- N, Q ≤ 2×10^5、A, B ≤ 10^9

## 考え方

### 境目の列

続いた n 個のプレゼントのかたまりを考えます。最初のテンション x が大きいほど、がっかりする回数は**多いか同じ**です（同じ回数の間は差が変わらず、先に大きい方が下がるため）。

だから、かたまりごとに、`c[k]` = 「k 回以上がっかりする、最小の x」の列（k = 0〜n、`c[0]` = マイナス無限大）を持てば、x に対する回数 k を**二分探索**で求められます。結果は `x + (n − k) A − k B` です。

### 2つのかたまりをつなぐ

左のかたまりで i 回がっかりする x の範囲は `c左[i] 〜 c左[i+1] − 1` です。その間、右に入る値は x に決まった数を足したものです。右で j 回以上がっかりするには、それが `c右[j]` 以上であればよいです。

i を増やすと、右に入る値の範囲は A + B だけずれるので、j は多くても1つもどるだけです。だから、2つの列は、長さに比例する時間でつなげます。

### 質問

質問を先に全部読み、加えるプレゼントも入れた全部の列で、**セグメント木**を作ります。質問は、「最初から n 個」のかたまりなので、左から大きい順に、多くても 19 個のかたまりを通ればよいです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 3 2
3 1 4 1
4
2 0
2 5
1 9
2 0
```

出力
```text
2
2
5
```

0 → 3 → 1 → 4 → 2、5 → 3 → 1 → 4 → 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, A, B = data[0], data[1], data[2]
    P = data[3:3 + N]
    queries = []  # (何個もらうか, 最初のテンション)
    for i in range(4 + N, 4 + N + 2 * data[3 + N], 2):
        if data[i] == 1:
            P.append(data[i + 1])
        else:
            queries.append((len(P), data[i + 1]))
    n = len(P)
    INF = 1 << 60
    # levels[h] には、長さ 2^h のかたまりの列（長さ 2^h + 2、最後は INF）を続けて入れる
    level = []
    for p in P:
        level += [-INF, p + 1, INF]
    levels = [level]
    size = 1
    while 2 * size <= n:
        old = levels[-1]
        w = size + 2
        W = 2 * size + 2
        blocks = n // (2 * size)
        new = [INF] * (blocks * W)
        for b in range(blocks):
            left, right = 2 * b * w, (2 * b + 1) * w
            base = b * W
            j = 0
            for i in range(size + 1):
                low, high = old[left + i], old[left + i + 1] - 1
                d = (size - i) * A - i * B
                while j <= size and high + d >= old[right + j]:
                    x = old[right + j] - d
                    if x < low:
                        x = low
                    if x < new[base + i + j]:
                        new[base + i + j] = x
                    j += 1
                if j > 0:
                    j -= 1
            new[base] = -INF
        levels.append(new)
        size *= 2
    out = []
    for m, x in queries:
        h = len(levels) - 1
        start = 0
        while start < m:
            size = 1 << h
            if start + size <= m:
                c = levels[h]
                base = (start >> h) * (size + 2)
                low, high = 0, size + 1  # c[low] <= x < c[high]
                while high - low > 1:
                    k = (low + high) // 2
                    if c[base + k] <= x:
                        low = k
                    else:
                        high = k
                x += (size - low) * A - low * B
                start += size
            h -= 1
        out.append(x)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log²(N + Q))

## 間違えやすいところ

- 境目には、「ちょうど k 回」ではなく「k 回以上」の最小の x を持ちます。

## 覚えておきたいこと

「大きいほど回数が増える」関数の合成は、**回数の境目の列**を持ち、2つを1回通るだけでつなぐ。

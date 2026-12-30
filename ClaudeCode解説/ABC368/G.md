# ABC368 G - Add and Multiply Queries

[問題ページ](https://atcoder.jp/contests/abc368/tasks/abc368_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：掛ける方がよいのは、60回以下**

## 問題の要約

数列 A, B があります。「A_i を変える」「B_i を変える」「v = 0 から始めて、i = l〜r の順に、v に A_i を足すか B_i を掛けるかを選び、最後の v の最大を答える」を Q 回行ってください（答えは 10^18 以下）。

- N, Q ≤ 10^5

## 考え方

v が大きいほど後も大きくなるので、毎回 `max(v + A_i, v × B_i)` を選べばよいです。

- `B_i = 1` のときは、必ず足す方がよい
- `B_i ≥ 2` のときは、v が 2 倍以上になる（v ≥ 1 なら）

答えが 10^18 以下なので、範囲の中の `B_i ≥ 2` の場所は、多くても **60 個くらい**しかありません。その間の `B_i = 1` の所は、A の合計をまとめて足せます。

### データ構造

- A の範囲の合計：**BIT**
- 次の `B_i ≥ 2` の場所：60 個ずつの場所を1つの整数の**ビット**で表し、一番下のビットを見る

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
1 2 3
1 3 2
3
3 1 3
1 1 4
3 1 3
```

出力
```text
6
24
```

最初は 1、max(3, 3) = 3、max(6, 6) = 6 です。次は 4、max(6, 12) = 12、24 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = [0] + data[1:1 + N]
    B = [0] + data[1 + N:1 + 2 * N]
    bit = A[:]
    for i in range(1, N + 1):
        j = i + (i & -i)
        if j <= N:
            bit[j] += bit[i]
    W = 60
    words = [0] * (N // W + 2)  # B >= 2 の場所
    for i in range(1, N + 1):
        if B[i] >= 2:
            words[i // W] |= 1 << i % W
    out = []
    p = 2 + 2 * N
    for _ in range(data[1 + 2 * N]):
        t, x, y = data[p], data[p + 1], data[p + 2]
        p += 3
        if t == 1:
            d = y - A[x]
            A[x] = y
            while x <= N:
                bit[x] += d
                x += x & -x
        elif t == 2:
            if (B[x] >= 2) != (y >= 2):
                words[x // W] ^= 1 << x % W
            B[x] = y
        else:
            l, r = x, y
            v = 0
            done = 0  # done 番目までの A の合計
            i = l - 1
            while i:
                done += bit[i]
                i &= i - 1
            k = l // W
            word = words[k] >> l % W << l % W
            last = r // W
            while True:
                while word == 0 and k < last:
                    k += 1
                    word = words[k]
                if word == 0:
                    break
                low = word & -word
                word ^= low
                q = k * W + low.bit_length() - 1
                if q > r:
                    break
                s = 0  # q-1 番目までの合計
                i = q - 1
                while i:
                    s += bit[i]
                    i &= i - 1
                v += s - done
                a = v + A[q]
                b = v * B[q]
                v = a if a > b else b
                done = s + A[q]
            s = 0
            i = r
            while i:
                s += bit[i]
                i &= i - 1
            out.append(v + s - done)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q × 60 log N)

## 間違えやすいところ

- v = 0 のうちは、掛けても 0 のままです。`max` を取れば、正しく足す方が選ばれます。

## 覚えておきたいこと

「答えが 10^18 以下」なら、**2倍以上になる回数は 60 回以下**。

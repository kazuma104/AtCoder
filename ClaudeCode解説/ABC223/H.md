# ABC223 H - Xor Query

[問題ページ](https://atcoder.jp/contests/abc223/tasks/abc223_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：新しい数を優先する基底**

## 問題の要約

数列 A の L 番目から R 番目までの中からいくつか選び、XOR を X にできるか判定してください。質問は Q 個あります。

- N ≤ 4×10^5、Q ≤ 2×10^5、値 < 2^60

## 考え方

### XOR の基底

数の集まりから XOR で作れる数は、「**基底**」という最大60個の数で表せます。基底は、一番上のビットがそれぞれ違う数の集まりです。X の上のビットから順に、同じビットを持つ基底で消していき、0 にできれば作れます。

### 区間の質問

質問を **R の小さい順**に処理します。A の数を左から順に基底に加え、R まで加えた時点で答えます。

L より左の数は使えません。そこで、基底のそれぞれの数に「**使った数の中で、一番左の場所**」を付けて、いつも**できるだけ右の数**で作るようにします。

新しい数 x（場所 p）を加えるとき、同じ一番上のビットの基底 b（場所 q）があれば、

- p > q なら、x と b を**入れ替える**（新しい方を基底に残す）
- その後 `x = x XOR b` として、下のビットへ進む

質問では、場所が L 以上の基底だけを使います。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2
1 2 3
1 2 3
2 3 2
```

出力
```text
Yes
Yes
```

1 XOR 2 = 3、2つ目は 2 をそのまま選べます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    asks = [[] for _ in range(N + 1)]
    pos = 2 + N
    for i in range(Q):
        asks[data[pos + 3 * i + 1]].append(i)

    base = [0] * 61  # base[k] = 一番上が k ビット目の数
    place = [0] * 61
    ans = [""] * Q
    for p in range(1, N + 1):
        x = data[1 + p]
        where = p
        while x:
            k = x.bit_length()
            if base[k] == 0:
                base[k] = x
                place[k] = where
                break
            if where > place[k]:  # 右の数を基底に残す
                base[k], x = x, base[k]
                place[k], where = where, place[k]
            x ^= base[k]
        for i in asks[p]:
            l = data[pos + 3 * i]
            x = data[pos + 3 * i + 2]
            while x:
                k = x.bit_length()
                if place[k] < l:
                    break
                x ^= base[k]
            ans[i] = "No" if x else "Yes"
    print("\n".join(ans))


main()
```

計算量：O((N + Q) × 60)

## 間違えやすいところ

- 場所を考えずに基底を作ると、L より左の数を使ってしまいます。

## 覚えておきたいこと

区間の質問は、**右端の順に処理して、新しい（右の）ものを優先**して残す。

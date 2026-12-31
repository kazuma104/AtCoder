# ABC426 F - Clearance

[問題ページ](https://atcoder.jp/contests/abc426/tasks/abc426_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：商品ごとに、売り切れる注文を先に求める**

## 問題の要約

商品 i の在庫は A_i 個です。Q 回、「商品 l〜r を k 個ずつ買う（足りない商品は、あるだけ全部買う）」注文があります。注文ごとに、買われた個数の合計を答えてください。

- N, Q ≤ 3×10^5

## 考え方

在庫が k 個以上ある商品は、ちょうど k 個減ります。足りない商品は 0 になり、その後はもう関係ありません。**売り切れは、1つの商品につき1回だけ**です。

そこで、注文を先に全部読み、2段階で考えます。

### 1. 商品ごとに、売り切れる注文を求める

商品を左から順に見ていきます。「今の商品をふくむ注文」だけを、**BIT** に置いておきます（場所 = 注文の番号、値 = k）。

- 商品 l に来たら k を加え、商品 r を過ぎたら k を引く

商品 i が売り切れるのは、注文を順に足した合計が、初めて A_i 以上になる注文です。BIT の上を、大きい幅から順に進む**二分探索**で見つかります。その注文では、残っていた分（A_i − その前までの合計）だけが売れます。

### 2. 注文を順に見る

「まだ売り切れていない商品」に 1 を置いた、もう1つの BIT を使います。注文 (l, r, k) の答えは、

```
k ×（l〜r の、まだ売り切れていない商品の個数） + （この注文で売り切れる商品の、残っていた分）
```

この注文で売り切れる商品は、先に BIT から取り除いておきます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
4 2 5
3
1 3 3
2 3 2
1 1 5
```

出力
```text
8
2
1
```

1回目は 3 + 2 + 3 = 8 個売れます。商品 2 は1回目、商品 3 は2回目、商品 1 は3回目で売り切れます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = [0] + data[1:1 + N]
    Q = data[1 + N]
    L = [0] + data[2 + N::3]
    R = [0] + data[3 + N::3]
    K = [0] + data[4 + N::3]
    start = [[] for _ in range(N + 2)]
    for q in range(1, Q + 1):
        start[L[q]].append(q)
        start[R[q] + 1].append(-q)  # マイナスは「取り除く」
    bit = [0] * (Q + 1)
    top = 1 << Q.bit_length()
    sold = [[] for _ in range(Q + 1)]  # その注文で売り切れる商品
    ans = [0] * (Q + 1)
    for i in range(1, N + 1):
        for q in start[i]:
            k = K[abs(q)]
            if q < 0:
                q, k = -q, -k
            while q <= Q:
                bit[q] += k
                q += q & -q
        rest = A[i]
        pos = 0
        step = top
        while step:  # 合計が A[i] より小さい間、進む
            j = pos + step
            if j <= Q and bit[j] < rest:
                pos = j
                rest -= bit[j]
            step >>= 1
        if pos < Q:
            sold[pos + 1].append(i)
            ans[pos + 1] += rest
    alive = [i & -i for i in range(N + 1)]  # 全部 1 を置いた BIT
    for q in range(1, Q + 1):
        for i in sold[q]:
            while i <= N:
                alive[i] -= 1
                i += i & -i
        c = 0
        i = R[q]
        while i:
            c += alive[i]
            i &= i - 1
        i = L[q] - 1
        while i:
            c -= alive[i]
            i &= i - 1
        ans[q] += c * K[q]
    print("\n".join(map(str, ans[1:])))


main()
```

計算量：O((N + Q) log(N + Q))

## 間違えやすいところ

- ちょうど在庫と同じ個数を買うときも、「売り切れ」として、残っていた分を足せば正しくなります。

## 覚えておきたいこと

「1つの物につき1回だけ起きること」は、**物ごとに、いつ起きるか**を先に求める。注文の番号を場所にした BIT の二分探索。

# ABC344 F - Earn to Advance

[問題ページ](https://atcoder.jp/contests/abc344/tasks/abc344_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：どこで一番多くかせぐかで状態を分ける**

## 問題の要約

N×N のマスを、左上から右下まで、右か下に進みます。マス (i, j) に1回とどまるとお金が P 増え、右に進むには R、下に進むには D 払います。所持金はマイナスにできません。右下に着くまでの最小の行動の回数を求めてください。

- N ≤ 80

## 考え方

### 後からかせいだことにする

お金が足りなくなったら、「今までに通ったマスの中で、**一番 P が大きいマス**で、もっと前にかせいでおいた」ことにすればよいです。

だから、状態は (今のマス, 今までに通った中で P が最大のマス) です。それぞれについて、`（回数, 所持金）` の一番よいものを持ちます。回数が少ない方がよく、同じ回数なら所持金が多い方がよいです。

### 回数が少ない方がよい理由

足りない分だけかせぐので、残りの所持金は、いつも最大の P より小さくなります。1回多く行動して増えるお金は P なので、回数が少ない方の人が1回かせげば、追いつけます。

### 計算の回数

マスが 6400、最大のマスも 6400 で、移動が2通りなので、約 `80⁴ ÷ 4 × 2` = 2000万回です。（最大のマスは、今のマスの左上にあるものだけ）

numpy を使い、最大のマスごとに分けず、「今のマスごとに、最大のマスの全部をまとめて」計算します。最大の P が同じ値なら区別しなくてよいので、P の値を番号に直しておきます。

## 小さい例で確認

入力
```text
3
1 2 3
3 1 2
2 1 1
1 2
4 3
4 2
1 5 7
5 3 3
```

出力
```text
8
```

公式の例と同じです。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    P = np.array(data[1:1 + N * N]).reshape(N, N)
    p = 1 + N * N
    R = [data[p + i * (N - 1):p + (i + 1) * (N - 1)] for i in range(N)]
    p += N * (N - 1)
    D = [data[p + i * N:p + (i + 1) * N] for i in range(N - 1)]
    values, number = np.unique(P, return_inverse=True)  # 小さい順
    number = number.reshape(N, N)
    INF = 1 << 60
    # state = (count, money)。count[k], money[k] は、
    # 今までの P の最大が values[k] のときの、最小の回数と、そのときの所持金の最大
    above = [None] * N  # 1 つ上の行の、同じ列の状態

    def pay(state, cost):  # cost を払って、1 マス進む
        count, money = state
        lack = np.maximum(0, cost - money)
        times = -(-lack // values)  # 足りない分をかせぐ回数
        return count + times + 1, money + times * values - cost

    def better(s, t):  # 回数が少ない方。同じなら所持金が多い方
        use = (s[0] < t[0]) | ((s[0] == t[0]) & (s[1] > t[1]))
        return np.where(use, s[0], t[0]), np.where(use, s[1], t[1])

    def arrive(state, k):  # P の番号が k のマスに着いた
        count, money = state
        c = count[:k + 1].min()
        x = money[:k + 1][count[:k + 1] == c].max()
        count[:k], money[:k] = INF, 0
        count[k], money[k] = c, x
        return count, money

    for i in range(N):
        left = None
        for j in range(N):
            state = np.full(len(values), INF), np.zeros(len(values), dtype=np.int64)
            if i == j == 0:
                state[0][0] = 0
            if j > 0:
                state = better(state, pay(left, R[i][j - 1]))
            if i > 0:
                state = better(state, pay(above[j], D[i - 1][j]))
            state = arrive(state, number[i, j])
            above[j] = left = state
    print(state[0].min())


main()
```

計算量：O(N⁴)

## 間違えやすいところ

- 先にどこでかせぐか決めようとすると、必要な金額が分からず、難しくなります。

## 覚えておきたいこと

「どこかで先に準備しておく」問題は、**今までの最大を状態に入れて、足りなくなったら後から足す**。

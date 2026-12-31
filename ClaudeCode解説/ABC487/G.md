# ABC487 G - D///v///s///ble

[問題ページ](https://atcoder.jp/contests/abc487/tasks/abc487_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ホールの条件を、全部の組について一度に調べる**

## 問題の要約

長さ L の数列 s を作ります。i = 1〜N のそれぞれで、「`s_k = A_i` で、しかも**番号 k が A_i の倍数**」である k が、B_i 個以上なければなりません。L の最小を求めてください。

- N ≤ 18、A_i ≤ 6×10^5、B_i ≤ 10^9

## 考え方

番号 k には、値を1つしか書けません。だから、「A_i の倍数の番号を B_i 個ずつ、重ならないように配る」問題です。

### ホールの条件

配れるかどうかは、次の条件で決まります（ホールの定理）。

> どの集まり U ⊆ {1, …, N} についても、「U のどれかの A_i の倍数である、L 以下の番号の個数」が、U の B_i の合計以上

### 倍数の個数

「どれかの倍数」の個数は、**包除原理**で、

```
Σ_{空でない V ⊆ U} （V の個数が奇数なら +、偶数なら −） ⌊ L ÷ lcm(V) ⌋
```

です。V ごとの値を先に計算し、「全部の部分集合の合計」を、いつもの方法（1つの要素ずつ足していく、O(2^N × N)）で求めれば、全部の U について一度に分かります。numpy で 1 回 数ミリ秒です。

### 二分探索

L が大きいほど条件は満たしやすいので、L を**二分探索**します。答えは `max(A) × ΣB` 以下です。

lcm は、とても大きくなったら、上限で止めておきます（⌊L ÷ lcm⌋ が 0 になるので）。

## 小さい例で確認

入力
```text
2
2 2
3 1
```

出力
```text
4
```

2 と 4 に「2」、3 に「3」を書きます。

## コード

```python
import numpy as np


def main():
    N = int(input())
    A, B = zip(*[map(int, input().split()) for _ in range(N)])
    top = max(A) * sum(B)
    lcm = np.ones(1, dtype=np.int64)
    need = np.zeros(1, dtype=np.int64)
    sign = -np.ones(1, dtype=np.int64)
    for a, b in zip(A, B):
        x = a // np.gcd(lcm, a)
        new = np.where(lcm > top // x, top + 1, lcm * x)  # 上限で止める
        lcm = np.concatenate((lcm, new))
        need = np.concatenate((need, need + b))
        sign = np.concatenate((sign, -sign))

    def ok(L):
        count = L // lcm * sign
        count[0] = 0  # 空の集まり
        for i in range(N):  # 部分集合の合計
            c = count.reshape(-1, 2, 1 << i)
            c[:, 1] += c[:, 0]
        return bool((count >= need).all())

    low, high = 0, top
    while high - low > 1:
        mid = (low + high) // 2
        if ok(mid):
            high = mid
        else:
            low = mid
    print(high)


main()
```

計算量：O(2^N × N × log(答え))

## 間違えやすいところ

- 割り切れるのは、数列の値ではなく**番号 k** です。

## 覚えておきたいこと

「重ならないように配れるか」は、**ホールの条件**。N が小さければ、全部の集まりを、包除原理と部分集合の合計で調べる。

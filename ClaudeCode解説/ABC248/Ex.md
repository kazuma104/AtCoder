# ABC248 Ex - Beautiful Subsequences

[問題ページ](https://atcoder.jp/contests/abc248/tasks/abc248_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中で分けて、4つの場合に数える**

## 問題の要約

順列 P の区間 [L, R] で、`最大 − 最小 ≤ R − L + K` となるものは何個ありますか。

- N ≤ 1.4×10^5、K ≤ 3

## 考え方

### 差は 0 以上

順列なので、`(最大 − 最小) − (R − L)` は必ず **0 以上**です。だから、この値が 0, 1, …, K の**ちょうどどれか**になるものを数えればよいです。

### 分割統治

列を真ん中で分け、左右にまたがる区間だけを数えます（片側だけの区間は、再帰で数える）。

左端 L を真ん中から左へ動かします。このとき、左側の最大と最小は広がる一方です。右端 R を次のように分けると、

1. 最大も最小も左側にある → R の範囲がすぐ計算できる
2. 最大は左、最小は右
3. 最大は右、最小は左
4. 最大も最小も右側にある

2〜4 では、条件が「(L だけの値) と (R だけの値) の差が 0〜K」の形になります。例えば 2 なら、

```
0 ≤ (最大L + L) − (最小R + R) ≤ K
```

R だけの値を**個数の表**に入れておけば、K+1 か所を見るだけで数えられます。L を動かすと、場合の境目の R は右へ動くだけなので、表の更新も合計 O(N) です。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 0
2 1 3
```

出力
```text
5
```

[1,3] だけが… 3つの1個の区間と [1,2]、[1,3] で5個です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, K = data[0], data[1]
    P = data[2:]
    OFFSET = N + 5
    c1 = [0] * (4 * N + 20)  # 最大は左、最小は右
    c2 = [0] * (4 * N + 20)  # 最大は右、最小は左
    c3 = [0] * (4 * N + 20)  # 両方とも右
    big = [0] * N  # 右側の、真ん中からの最大
    small = [0] * N
    ans = N  # 長さ 1 の区間
    stack = [(0, N)]
    while stack:
        l, r = stack.pop()
        if r - l < 2:
            continue
        m = (l + r) // 2
        stack.append((l, m))
        stack.append((m, r))
        a = b = P[m]
        for j in range(m, r):
            x = P[j]
            if x > a:
                a = x
            if x < b:
                b = x
            big[j] = a
            small[j] = b
            c3[a - b - j + OFFSET] += 1

        p = q = m  # 最大が左にあるのは j < p、最小が左にあるのは j < q
        a = b = P[m - 1]
        for i in range(m - 1, l - 1, -1):
            x = P[i]
            if x > a:
                a = x
            if x < b:
                b = x
            while p < r and big[p] < a:
                c1[small[p] + p] += 1
                c2[big[p] - p + OFFSET] -= 1
                if p >= q:  # 初めて「両方とも右」でなくなった
                    c3[big[p] - small[p] - p + OFFSET] -= 1
                p += 1
            while q < r and small[q] > b:
                c1[small[q] + q] -= 1
                c2[big[q] - q + OFFSET] += 1
                if q >= p:
                    c3[big[q] - small[q] - q + OFFSET] -= 1
                q += 1
            # 1. 両方とも左
            low = a - b + i - K
            if low < m:
                low = m
            high = p if p < q else q
            if high > low:
                ans += high - low
            # 2. と 3.
            if q < p:
                for k in range(K + 1):
                    if a + i - k >= 0:
                        ans += c1[a + i - k]
            elif p < q:
                for k in range(K + 1):
                    ans += c2[b - i + k + OFFSET]
            # 4. 両方とも右
            for k in range(K + 1):
                ans += c3[k - i + OFFSET]

        for j in range(m, r):  # 表を元にもどす
            c1[small[j] + j] = 0
            c2[big[j] - j + OFFSET] = 0
            c3[big[j] - small[j] - j + OFFSET] = 0
    print(ans)


main()
```

計算量：O(K × N log N)

## 間違えやすいところ

- 「≤ K」のまま数えようとすると大変ですが、「0 以上」と分かっているので、K+1 個の値だけを見ればよくなります。

## 覚えておきたいこと

区間の最大と最小の条件は、**分割統治で4つの場合**に分けると、左右の値を分離できる。

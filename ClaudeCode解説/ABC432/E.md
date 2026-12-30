# ABC432 E - Clamp

[問題ページ](https://atcoder.jp/contests/abc432/tasks/abc432_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：l 以下、間、r 以上に分けて BIT で数える**

## 問題の要約

数列 A に、「A_x を y に変える」「Σ max(l, min(r, A_i)) を答える」を Q 回行ってください。

- N ≤ 5×10^5、Q ≤ 2×10^5、値は 5×10^5 以下

## 考え方

`max(l, min(r, A))` は、

- l ≥ r のとき：A が何でも l になる（min(r, A) ≤ r ≤ l だから）
- l < r のとき：A が l 以下なら l、r 以上なら r、その間なら A のまま

だから、l < r のときの答えは

```
l × （A ≤ l の個数） + （l < A ≤ r の合計） + r × （A > r の個数）
```

「値が v 以下のものの個数と合計」を、値を場所にした **BIT**（個数の BIT と合計の BIT）で求めます。値の変更も O(log) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 4
1 5 3
2 2 4
1 2 0
2 2 4
2 4 2
```

出力
```text
9
7
12
```

最初は 2 + 4 + 3 = 9 です。最後は l ≥ r なので 4 × 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    V = 500001  # 値 a を、場所 a + 1 に置く
    count = [0] * (V + 1)
    total = [0] * (V + 1)
    for a in A:
        count[a + 1] += 1
        total[a + 1] += a
    for i in range(1, V + 1):
        j = i + (i & -i)
        if j <= V:
            count[j] += count[i]
            total[j] += total[i]
    out = []
    for q in range(2 + N, 2 + N + 3 * Q, 3):
        kind, l, r = data[q], data[q + 1], data[q + 2]
        if kind == 1:
            x, y = l - 1, r
            i = A[x] + 1
            while i <= V:
                count[i] -= 1
                total[i] -= A[x]
                i += i & -i
            A[x] = y
            i = y + 1
            while i <= V:
                count[i] += 1
                total[i] += y
                i += i & -i
        elif l >= r:
            out.append(l * N)
        else:
            c1 = s1 = c2 = s2 = 0
            i = l + 1
            while i:
                c1 += count[i]
                s1 += total[i]
                i &= i - 1
            i = r + 1
            while i:
                c2 += count[i]
                s2 += total[i]
                i &= i - 1
            out.append(l * c1 + s2 - s1 + r * (N - c2))
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log V)

## 間違えやすいところ

- l > r の質問もあります。

## 覚えておきたいこと

値で場合が分かれる合計は、**値を場所にした、個数と合計の BIT**。

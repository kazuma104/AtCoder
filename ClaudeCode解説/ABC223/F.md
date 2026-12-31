# ABC223 F - Parenthesis Checking

[問題ページ](https://atcoder.jp/contests/abc223/tasks/abc223_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：合計と最小値を持つセグメント木**

## 問題の要約

括弧の列 S に、「2文字を入れ替える」「l 文字目から r 文字目が正しい括弧列か判定する」という操作を行います。

- N, Q ≤ 2×10^5

## 考え方

`(` を +1、`)` を −1 とします。正しい括弧列の条件は次の2つです。

- 全体の合計が 0
- 前から足していくとき、**途中で一度もマイナスにならない**

そこで、**セグメント木**の区間ごとに、

- `total` = 合計
- `low` = 前から足していったときの最小値

を持ちます。左と右の区間を合わせるときは、

```
total = 左の total + 右の total
low = min(左の low, 左の total + 右の low)
```

です。1文字変えるときも、区間を調べるときも、O(log N) です。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 3
(())
2 1 4
1 1 4
2 1 4
```

出力
```text
Yes
No
```

入れ替えると `)()(` になります。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N, Q = int(data[0]), int(data[1])
    S = [1 if c == "(" else -1 for c in data[2]]
    SIZE = 1
    while SIZE < N:
        SIZE *= 2
    total = [0] * (2 * SIZE)
    low = [0] * (2 * SIZE)

    def merge(i):
        l, r = 2 * i, 2 * i + 1
        total[i] = total[l] + total[r]
        low[i] = min(low[l], total[l] + low[r])

    def put(i, x):
        i += SIZE
        total[i] = x
        low[i] = min(0, x)
        while i > 1:
            i //= 2
            merge(i)

    for i, x in enumerate(S):
        total[SIZE + i] = x
        low[SIZE + i] = min(0, x)
    for i in range(SIZE - 1, 0, -1):
        merge(i)

    out = []
    for i in range(3, 3 + 3 * Q, 3):
        l, r = int(data[i + 1]) - 1, int(data[i + 2]) - 1
        if data[i] == "1":
            if S[l] != S[r]:
                S[l], S[r] = S[r], S[l]
                put(l, S[l])
                put(r, S[r])
        else:
            a, b = l + SIZE, r + 1 + SIZE
            left_total = left_low = 0  # 左側から集めた分
            right_total = right_low = 0  # 右側から集めた分
            while a < b:
                if a & 1:
                    left_low = min(left_low, left_total + low[a])
                    left_total += total[a]
                    a += 1
                if b & 1:
                    b -= 1
                    right_low = min(low[b], total[b] + right_low)
                    right_total += total[b]
                a //= 2
                b //= 2
            ok = left_total + right_total == 0 and min(left_low, left_total + right_low) == 0
            out.append("Yes" if ok else "No")
    print("\n".join(out))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 左と右は順番が大事なので、左側から集めた分と右側から集めた分を分けて持ちます。

## 覚えておきたいこと

正しい括弧列は「**合計 0、途中の最小値 0**」。変更があるならセグメント木。

# ABC473 F - A/AB Insertion

[問題ページ](https://atcoder.jp/contests/abc473/tasks/abc473_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：A の個数が、いつも B の個数以上**

## 問題の要約

A と B の文字列 S に、「i 文字目を c に変える」「l〜r 文字目の文字列が、空の文字列に A か AB を好きな場所に挿入することをくり返して作れるかを答える」を Q 回行ってください。

- N ≤ 5×10^5、Q ≤ 2×10^5

## 考え方

### 作れる条件

B は、必ず A のすぐ後ろに付いて入ります。その間に何を挿入しても、B より前に、組の A があります。だから、「**どの先頭部分でも、A の個数が B の個数以上**」です。

逆に、この条件を満たせば、括弧の列のように、B ごとに前の A と組にできるので、作れます。

### セグメント木

A を +1、B を −1 として、区間ごとに、

- `s` = 合計
- `low` = 左はしからの累積和の最小（空の 0 も入れる）

を持ちます。左右を合わせるときは、`low = min(左の low, 左の s + 右の low)` です。

l〜r の low が 0 なら Yes です。区間の木を、左から順に合わせて求めます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
ABBAA
4
2 1 2
2 1 3
1 2 A
2 1 3
```

出力
```text
Yes
No
Yes
```

ABB は B が多すぎます。AAB になれば作れます。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = data[1]
    Q = int(data[2])
    size = 1 << (N - 1).bit_length()
    s = [0] * (2 * size)
    low = [0] * (2 * size)
    for i in range(N):
        if S[i] == "A":
            s[size + i] = 1
        else:
            s[size + i] = low[size + i] = -1
    for v in range(size - 1, 0, -1):
        l = 2 * v
        s[v] = s[l] + s[l + 1]
        low[v] = min(low[l], s[l] + low[l + 1])
    out = []
    for q in range(3, 3 + 3 * Q, 3):
        if data[q] == "1":
            v = size + int(data[q + 1]) - 1
            if data[q + 2] == "A":
                s[v], low[v] = 1, 0
            else:
                s[v] = low[v] = -1
            v >>= 1
            while v:
                l = 2 * v
                x = s[l]
                s[v] = x + s[l + 1]
                a, b = low[l], x + low[l + 1]
                low[v] = a if a < b else b
                v >>= 1
        else:
            l, r = size + int(data[q + 1]) - 1, size + int(data[q + 2])
            total = lowest = 0  # 左側の合計と最小
            right = 0  # 右側（まだ左とつないでいない部分）の最小
            while l < r:
                if l & 1:
                    x = total + low[l]
                    if x < lowest:
                        lowest = x
                    total += s[l]
                    l += 1
                if r & 1:
                    r -= 1
                    x = s[r] + right
                    right = low[r] if low[r] < x else x
                l >>= 1
                r >>= 1
            out.append("Yes" if min(lowest, total + right) >= 0 else "No")
    print("\n".join(out))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 個数だけでなく、全部の先頭部分で確かめます。"BA" は作れません。

## 覚えておきたいこと

「A か AB を挿入」は、**括弧の列の、閉じていないものがあってもよい形**。累積和の最小を持つセグメント木。

# ABC486 F - Increasing Diversity

[問題ページ](https://atcoder.jp/contests/abc486/tasks/abc486_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：空いている数を、一番近い余りでうめる**

## 問題の要約

黒板に、整数 A_i が B_i 個ずつ書かれています（A_i は全部違う）。「1つ選んで 1 増やす」を M 回まで行うとき、書かれている整数の種類の数の最大を求めてください（N の合計は 2×10^5 以下）。

- A_i, B_i ≤ 10^9、M ≤ 10^18

## 考え方

もとの A_i は、1個ずつ残しておきます。`B_i − 1` 個の**余り**を、まだない整数（空き）へ動かすと、1つにつき種類が 1 増えます。a から t へ動かすコストは `t − a` です。

### 組の作り方

空きを小さい順に見て、それぞれを、**一番近い（一番右の）左側の余り**と組にします。余りをスタックで持てば、一番上から使うだけです（かっこの対応と同じ）。

こうして作った組を、**コストの小さい順**に、合計が M をこえるまで選ぶのが最善です。どの空きを選ぶ場合も、近い余りから使う方が、合計で損をしないからです。

### まとめて計算する

空きも余りも、10^9 個くらいあります。同じ a の余り m 個で、続いた空き m 個をうめると、コストは `x, x + 1, …, x + m − 1` の**続いた範囲**になります。範囲の個数は 2N 個以下です。

コスト x のとき、範囲が何個重なっているか w を、いもす法で求めます。w が同じ間は、コスト x, x + 1, … をそれぞれ w 個ずつ選べるので、何段まで全部選べるかを、二分探索で求めます。

## 小さい例で確認

入力
```text
1
2 4
1 3
3 1
```

出力
```text
4
```

1 が 2 個余っています。2 へは 1、4 へは 3 かかります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        p += 2
        A = sorted(zip(data[p:p + 2 * N:2], data[p + 1:p + 2 * N:2]))
        p += 2 * N
        events = []  # （コスト、重なりの変化）
        stack = []
        for i in range(N):
            a, b = A[i]
            if b > 1:
                stack.append((a, b - 1))
            t = a + 1
            end = A[i + 1][0] if i + 1 < N else 1 << 60
            while stack and t < end:
                a, c = stack.pop()
                m = min(c, end - t)
                events.append((t - a, 1))
                events.append((t - a + m, -1))
                t += m
                if c > m:
                    stack.append((a, c - m))
        events.sort()
        ans = N
        w = 0
        for i in range(len(events) - 1):
            x, change = events[i]
            w += change
            length = events[i + 1][0] - x
            if length == 0 or w == 0:
                continue
            low, high = 0, length + 1  # low 段は全部選べる
            while high - low > 1:
                m = (low + high) // 2
                if w * (m * x + m * (m - 1) // 2) <= M:
                    low = m
                else:
                    high = m
            ans += w * low
            M -= w * (low * x + low * (low - 1) // 2)
            if low < length:
                ans += M // (x + low)  # 最後の段は、買える分だけ
                break
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 1つの組に使った余りを、もう1回使うことはできません。

## 覚えておきたいこと

「左の余りで、右の空きをうめる」は、**スタックで近い順に組**を作り、コストの小さい順に選ぶ。

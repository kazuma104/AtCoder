# ABC256 Ex - I like Query Problem

[問題ページ](https://atcoder.jp/contests/abc256/tasks/abc256_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部同じ値の区間はまとめて割る**

## 問題の要約

数列に対して、「L〜R を x で割って切り捨てる」「L〜R を全部 y にする」「L〜R の合計を答える」を Q 回行います。

- N ≤ 5×10^5、Q ≤ 10^5、x ≥ 2

## 考え方

### 割り算の回数は少ない

a_i ≤ 10^5 なので、2以上で割ることを17回ほど繰り返すと 0 になります。だから、割り算だけなら、1つずつ計算しても合計 `17N` 回です。

「全部 y にする」と、値がまた大きくなりますが、そのときは**範囲の値が全部同じ**になります。全部同じなら、1つの値としてまとめて割れます。

### セグメント木

それぞれの区間に、

- 合計
- 全部同じ値なら、その値（違うなら −1）

を持ちます。割り算では、範囲に全部入る区間でも、**値がばらばらなら子に進み**、全部同じならそこで割って止まります。割り算を繰り返すと値がそろっていくので、全体の計算は多くなりません。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 4
5 8 8 3
1 1 3 3
3 1 4
2 2 4 6
3 1 4
```

出力
```text
8
19
```

5, 8, 8, 3 → 1, 2, 2, 3 → 1, 6, 6, 6 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    SIZE = 1
    while SIZE < N:
        SIZE *= 2
    total = [0] * (2 * SIZE)
    same = [0] * (2 * SIZE)  # 全部同じならその値、違うなら -1
    for i in range(N):
        total[SIZE + i] = same[SIZE + i] = data[2 + i]
    for i in range(SIZE - 1, 0, -1):
        a, b = 2 * i, 2 * i + 1
        total[i] = total[a] + total[b]
        same[i] = same[a] if same[a] == same[b] else -1

    def push(i, half):  # 全部同じ値であることを子に伝える
        x = same[i]
        if x >= 0:
            same[2 * i] = same[2 * i + 1] = x
            total[2 * i] = total[2 * i + 1] = x * half

    def pull(i):
        a = 2 * i
        total[i] = total[a] + total[a + 1]
        same[i] = same[a] if same[a] == same[a + 1] else -1

    def divide(i, l, r, L, R, x):
        if L <= l and r <= R and same[i] >= 0:
            same[i] //= x
            total[i] = same[i] * (r - l)
            return
        m = (l + r) // 2
        push(i, m - l)
        if L < m:
            divide(2 * i, l, m, L, R, x)
        if m < R:
            divide(2 * i + 1, m, r, L, R, x)
        pull(i)

    def assign(i, l, r, L, R, y):
        if L <= l and r <= R:
            same[i] = y
            total[i] = y * (r - l)
            return
        m = (l + r) // 2
        push(i, m - l)
        if L < m:
            assign(2 * i, l, m, L, R, y)
        if m < R:
            assign(2 * i + 1, m, r, L, R, y)
        pull(i)

    def get(i, l, r, L, R):
        if L <= l and r <= R:
            return total[i]
        if same[i] >= 0:
            return same[i] * (min(r, R) - max(l, L))
        m = (l + r) // 2
        s = 0
        if L < m:
            s += get(2 * i, l, m, L, R)
        if m < R:
            s += get(2 * i + 1, m, r, L, R)
        return s

    pos = 2 + N
    out = []
    for _ in range(Q):
        t, L, R = data[pos], data[pos + 1] - 1, data[pos + 2]
        pos += 3
        if t == 3:
            out.append(get(1, 0, SIZE, L, R))
        else:
            if t == 1:
                divide(1, 0, SIZE, L, R, data[pos])
            else:
                assign(1, 0, SIZE, L, R, data[pos])
            pos += 1
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q log N) × log(最大値))

## 間違えやすいところ

- 割り算は「予定」として親に貯めておくだけではうまくいきません（切り捨てがあるので、合計だけからは計算できない）。

## 覚えておきたいこと

切り捨ての割り算は、**すぐに値がそろう**。全部同じ区間はまとめて処理するセグメント木。

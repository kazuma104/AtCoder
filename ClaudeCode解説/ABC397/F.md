# ABC397 F - Variety Split Hard

[問題ページ](https://atcoder.jp/contests/abc397/tasks/abc397_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つ目の区切りを動かし、1つ目の区切りの点数を区間に足す**

## 問題の要約

数列 A を2か所で3つに分けます。それぞれに含まれる数の種類数の和の、最大を求めてください。

- N ≤ 3×10^5

## 考え方

1つ目の区切りを i（先頭から i 個）、2つ目を j（先頭から j 個）とします。

```
score(i, j) = 左の種類数(i) + 真ん中の種類数(i+1 〜 j) + 右の種類数(j+1 〜)
```

j を1ずつ増やすと、真ん中に `A_j` が加わります。`A_j` が直前に出た場所を p とすると、真ん中に p が入っていない、つまり `i ≥ p` のときだけ、種類数が 1 増えます。

だから、i ごとに `左(i) + 真ん中(i, j)` を持つ配列で、「**区間 [p, j − 1] に 1 を足す**」「i = 1〜j−1 の最大を求める」ができればよいです。**セグメント木**を使います。

まだ使えない i（j 以上）は、とても小さい値にしておき、j が進むたびに1つずつ使えるようにします。すると、最大は、いつも全体の最大（木の根）です。

「区間に足す」印は、下へ伝えずに、その場所に残しておきます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
3 1 4 1 5
```

出力
```text
5
```

どう分けても 5 が最大です。

## コード

```python
def main():
    N = int(input())
    A = list(map(int, input().split()))
    # right[j] = j 番目（0 から）から最後までの種類数
    right = [0] * (N + 1)
    seen = [False] * (N + 1)
    for i in range(N - 1, -1, -1):
        right[i] = right[i + 1] + (not seen[A[i]])
        seen[A[i]] = True
    size = 1
    while size < N + 1:
        size *= 2
    LOW = -(1 << 40)
    top = [LOW] * (2 * size)  # 区間の最大（自分に残した足し算も含む）
    add = [0] * (2 * size)
    last = [0] * (N + 1)  # 最後に出た場所（1 から。なければ 0）
    left = 0  # 先頭から j-1 個の種類数
    best = 0
    for j in range(1, N):  # 真ん中の右はしが j 個目
        a = A[j - 1]
        # i = j - 1 を使えるようにする（真ん中は A_j だけになる）
        if j >= 2:
            v = j - 1 + size
            x = left  # この後、区間 [p, j-1] に 1 を足す
            w = v >> 1
            while w:
                x -= add[w]
                w >>= 1
            top[v] = x
            v >>= 1
            while v:
                y = top[2 * v]
                if top[2 * v + 1] > y:
                    y = top[2 * v + 1]
                top[v] = y + add[v]
                v >>= 1
        l, r = last[a] + size, j + size
        l0, r0 = l, r - 1
        while l < r:
            if l & 1:
                top[l] += 1
                add[l] += 1
                l += 1
            if r & 1:
                r -= 1
                top[r] += 1
                add[r] += 1
            l >>= 1
            r >>= 1
        for v in (l0 >> 1, r0 >> 1):
            while v:
                y = top[2 * v]
                if top[2 * v + 1] > y:
                    y = top[2 * v + 1]
                top[v] = y + add[v]
                v >>= 1
        if j >= 2 and top[1] + right[j] > best:
            best = top[1] + right[j]
        if last[a] == 0:
            left += 1
        last[a] = j
    print(best)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 3つとも空でないようにします（1 ≤ i < j ≤ N − 1）。

## 覚えておきたいこと

区間の種類数は、**右はしを1つ進めると、左はしの範囲に +1**。セグメント木で最大を取る。

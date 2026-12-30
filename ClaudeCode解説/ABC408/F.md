# ABC408 F - Athletic

[問題ページ](https://atcoder.jp/contests/abc408/tasks/abc408_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：低い足場から順に、範囲の最大を使う**

## 問題の要約

N 個の足場の高さは 1〜N の順列です。足場 i から、高さが D 以上低く、距離が R 以下の足場へ移動できます。移動できる回数の最大を求めてください。

- N ≤ 5×10^5

## 考え方

`f[i]` = 足場 i から始めたときの、移動の回数の最大、とします。

```
f[i] = max( f[j] ) + 1    （H_j ≤ H_i − D、|i − j| ≤ R）
```

低い足場から順に求めます。高さ h の足場を求める前に、高さ `h − D` の足場の f を、**セグメント木**（範囲の最大）の場所 j に入れます。すると、セグメント木には「高さが h − D 以下の足場」だけが入っているので、`i − R 〜 i + R` の最大を取るだけです。

- 値を入れるとき、上の区間の最大が変わらなければ、そこで止めてよい

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 2 1
5 3 1 4 2
```

出力
```text
2
```

5 → 3 → 1 と2回移動できます。

## コード

```python
def main():
    N, D, R = map(int, input().split())
    H = list(map(int, input().split()))
    where = [0] * (N + 1)
    for i, h in enumerate(H):
        where[h] = i
    size = 1
    while size < N:
        size *= 2
    tree = [-1] * (2 * size)
    f = [0] * N
    ans = 0
    for h in range(1, N + 1):
        if h > D:
            j = where[h - D]
            x = f[j]
            v = j + size
            while v and tree[v] < x:
                tree[v] = x
                v >>= 1
        i = where[h]
        l = max(0, i - R) + size
        r = min(N, i + R + 1) + size
        best = -1
        while l < r:
            if l & 1:
                if tree[l] > best:
                    best = tree[l]
                l += 1
            if r & 1:
                r -= 1
                if tree[r] > best:
                    best = tree[r]
            l >>= 1
            r >>= 1
        f[i] = best + 1
        if best >= ans:
            ans = best + 1
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 何も入っていない範囲の最大は −1 にすると、+1 して 0 になります。

## 覚えておきたいこと

「値の条件」は**処理する順番**で、「場所の条件」は**セグメント木の範囲**で扱う。

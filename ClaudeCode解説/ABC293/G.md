# ABC293 G - Triple Index

[問題ページ](https://atcoder.jp/contests/abc293/tasks/abc293_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間を少しずつ動かす順番を工夫する**

## 問題の要約

数列 A と Q 個の質問 [l, r] があります。`l ≤ i < j < k ≤ r` で `A_i = A_j = A_k` となる組の個数を答えてください。

- N, Q ≤ 2×10^5

## 考え方

区間の中に数 v が c 個あれば、v でできる組は `C(c, 3)` 個です。

区間に数 v を1個**加える**と、組は `C(c, 2)`（前からある c 個から2つを選ぶ）だけ増えます。1個**取り除く**と、残りを c 個として `C(c, 2)` だけ減ります。だから、区間の端を1つ動かすのは O(1) です。

### Mo のアルゴリズム

質問の順番を工夫して、端を動かす回数を少なくします。

1. 左端 l を、`N ÷ √Q` くらいの幅のブロックに分ける
2. 同じブロックの質問を、右端 r の順に並べる（1つおきに逆順にすると、もっと少なくなる）

すると、動かす回数は、全体で約 `N√Q` = 9000万回で済みます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 2
1 1 1 1 2
1 4
2 5
```

出力
```text
4
1
```

1 が4個なので C(4, 3) = 4 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    L = [x - 1 for x in data[2 + N::2]]
    R = data[3 + N::2]
    width = max(1, int(N / Q**0.5))

    def key(q):
        block = L[q] // width
        return (block, R[q] if block % 2 == 0 else -R[q])

    count = [0] * (max(A) + 1)
    ans = [0] * Q
    l = r = 0  # 今の区間は [l, r)
    now = 0
    for q in sorted(range(Q), key=key):
        goal_l, goal_r = L[q], R[q]
        while l > goal_l:
            l -= 1
            c = count[A[l]]
            now += c * (c - 1) // 2
            count[A[l]] = c + 1
        while r < goal_r:
            c = count[A[r]]
            now += c * (c - 1) // 2
            count[A[r]] = c + 1
            r += 1
        while l < goal_l:
            c = count[A[l]] - 1
            now -= c * (c - 1) // 2
            count[A[l]] = c
            l += 1
        while r > goal_r:
            r -= 1
            c = count[A[r]] - 1
            now -= c * (c - 1) // 2
            count[A[r]] = c
        ans[q] = now
    print("\n".join(map(str, ans)))


main()
```

計算量：O(N√Q)

## 間違えやすいところ

- 先に縮めると、区間が一時的に逆向きになることがあります。広げてから縮めます。

## 覚えておきたいこと

区間の端を1つ動かすのが簡単なら、**Mo のアルゴリズム**で質問の順番を並べ替える。

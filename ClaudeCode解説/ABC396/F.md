# ABC396 F - Rotated Inversions

[問題ページ](https://atcoder.jp/contests/abc396/tasks/abc396_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番大きい値が 0 にもどるときだけ変わる**

## 問題の要約

数列 A の全部に k を足して M で割った余りを B とします。`k = 0, 1, …, M−1` の全部について、B の転倒数（i < j で B_i > B_j となる組の数）を求めてください。

- N, M ≤ 2×10^5

## 考え方

k = 0 の転倒数は、**BIT** で求めます。

k を1増やすと、全部が 1 増えますが、値が M − 1 だったものだけが **0 にもどります**。それ以外の大小関係は変わりません。

M − 1 だったものが c 個あり、その中の t 番目（0 から数える）が場所 p にあるとします。

- 前：一番大きいので、自分より右にある、他の値のもの全部と逆の関係。`(N − 1 − p) − (c − 1 − t)` 個
- 後：一番小さくなるので、自分より左にある、他の値のもの全部と逆の関係。`p − t` 個

この差を足すだけです。同じ値同士は、いつも逆の関係になりません。

値ごとに場所のリストを作っておけば、全部で O(N + M) です。k から k + 1 になるとき、M − 1 だったのは、元の値が `M − 1 − k` のものです。

## 小さい例で確認

入力
```text
3 3
2 1 0
```

出力
```text
3
1
1
```

B は (2,1,0), (0,2,1), (1,0,2) です。

## コード

```python
def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    bit = [0] * (M + 1)
    inversions = 0
    for i, a in enumerate(A):
        small = 0  # 左にある、a 以下の個数
        p = a + 1
        while p:
            small += bit[p]
            p &= p - 1
        inversions += i - small
        p = a + 1
        while p <= M:
            bit[p] += 1
            p += p & -p
    places = [[] for _ in range(M)]
    for i, a in enumerate(A):
        places[a].append(i)
    out = []
    for k in range(M):
        out.append(inversions)
        line = places[M - 1 - k]
        c = len(line)
        for t, p in enumerate(line):
            inversions += (p - t) - ((N - 1 - p) - (c - 1 - t))
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log M + M)

## 間違えやすいところ

- k ごとに転倒数を計算し直すと、間に合いません。

## 覚えておきたいこと

「少しずつずらす」問題は、**変わるものだけ**を見て、差を足していく。

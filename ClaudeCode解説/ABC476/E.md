# ABC476 E - Min-Max Swap

[問題ページ](https://atcoder.jp/contests/abc476/tasks/abc476_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間の最小と最大を、セグメント木で見つける**

## 問題の要約

順列 P に、「P_L 〜 P_R の中の、最小の要素と最大の要素の場所を入れかえる」を M 回行った後の P を求めてください。

- N, M ≤ 2×10^5

## 考え方

1回の操作で変わるのは、2か所だけです。必要なのは、区間の最小と最大を速く求め、1か所を変えることなので、**セグメント木**を使います。最小用と最大用の 2 つを作ります。

順列なので、値から場所がすぐに分かるように、`place[値] = 場所` も持っておきます。

1. 区間の最小 x と最大 y を求める
2. x の場所に y を、y の場所に x を書く（両方の木と、place を直す）

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 2
3 1 4 2
1 3
2 4
```

出力
```text
3 1 4 2
```

(3, 4, 1, 2) → (3, 1, 4, 2) です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    P = data[2:2 + N]
    size = 1 << (N - 1).bit_length()
    small = [N + 1] * (2 * size)
    big = [0] * (2 * size)
    place = [0] * (N + 2)
    for i, x in enumerate(P):
        small[size + i] = big[size + i] = x
        place[x] = size + i
    for v in range(size - 1, 0, -1):
        small[v] = min(small[2 * v], small[2 * v + 1])
        big[v] = max(big[2 * v], big[2 * v + 1])

    def write(v, x):
        small[v] = big[v] = x
        place[x] = v
        v >>= 1
        while v:
            a, b = small[2 * v], small[2 * v + 1]
            small[v] = a if a < b else b
            a, b = big[2 * v], big[2 * v + 1]
            big[v] = a if a > b else b
            v >>= 1

    for q in range(2 + N, 2 + N + 2 * M, 2):
        l, r = data[q] - 1 + size, data[q + 1] + size
        x, y = N + 1, 0
        while l < r:
            if l & 1:
                if small[l] < x:
                    x = small[l]
                if big[l] > y:
                    y = big[l]
                l += 1
            if r & 1:
                r -= 1
                if small[r] < x:
                    x = small[r]
                if big[r] > y:
                    y = big[r]
            l >>= 1
            r >>= 1
        i, j = place[x], place[y]
        write(i, y)
        write(j, x)
    print(*small[size:size + N])


main()
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 値を変えたら、place も直します。

## 覚えておきたいこと

「区間の最小・最大」と「1か所の変更」は、**セグメント木**。

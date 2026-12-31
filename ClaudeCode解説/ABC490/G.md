# ABC490 G - Line of 8 Colors

[問題ページ](https://atcoder.jp/contests/abc490/tasks/abc490_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色の順番を全部試し、ぶつかったかたまりを合わせる**

## 問題の要約

数直線の違う整数の場所に、N 人が立っていて、色は 8 種類です。全員を違う整数の場所へ動かし、色ごとに、続いた場所に並ぶようにします（色の順番は自由）。動く距離の合計の最小を求めてください。

- N ≤ 2×10^5、X_i ≤ 10^9

## 考え方

### 1つの色

色 c の人を左から順に X_0, X_1, … とします。並ぶ場所の始まりを s とすると、左から順に対応させるのが最善で、コストは `Σ |X_k − (s + k)| = Σ |(X_k − k) − s|` です。つまり、`Y_k = X_k − k` の**中央値**が、一番よい s です。

### 色の順番を決めたとき

色の順番は `8! = 40320` 通りです。全部試します。

順番が決まると、前にある色の人数の合計 `off` が決まります。`t = s − off` とおくと、「重ならない」条件は、**t が左から順に減らない**ことになります。

色を左から順に加えていきます。

- 新しい色の一番よい t が、前のかたまりの t 以上なら、そのまま
- 小さければ、ぶつかるので、前のかたまりと**合わせて、同じ t** にする。合わせた全員の `Y_k − off` の中央値が、新しい t。さらに前ともぶつかれば、くり返す

これは「合わせていく方法（PAV）」と呼ばれ、最善になることが知られています。

### 速くする

- 順番は、深さ優先探索で作る。途中までが同じなら、計算を使い回せる
- 合わせた中央値は、t を二分探索する。「t 以下の個数」を色ごとに求めて足す。個数は、場所を大きく区切った表で、すぐに近くまで分かる
- 新しい t は、必ず 2 つのかたまりの t の間にあるので、探す範囲も小さい
- 途中のコストと、残りの色を別々に最善にしたコストの合計が、今までの答え以上なら、やめる

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
0 1
1 2
2 1
```

出力
```text
2
```

色 1 の 2 人を (0, 1)、色 2 を 2 へ動かします（1 + 1）。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    people = [[] for _ in range(9)]
    for x, c in zip(data[1::2], data[2::2]):
        people[c].append(x)
    Y = []
    for xs in people:
        if xs:
            xs.sort()
            Y.append([x - k + N for k, x in enumerate(xs)])  # マイナスにならないように N を足す
    C = len(Y)
    size = [len(y) for y in Y]
    total = []  # 先頭からの合計
    table = []  # 大きく区切った場所ごとの、それより小さい個数
    SHIFT = 13
    top = (10**9 + N >> SHIFT) + 2
    for y in Y:
        s = [0]
        for a in y:
            s.append(s[-1] + a)
        total.append(s)
        t = [0] * (top + 1)
        for a in y:
            t[(a >> SHIFT) + 1] += 1
        for i in range(top):
            t[i + 1] += t[i]
        table.append(t)

    def count(c, x):  # 色 c の中で、x 以下の個数
        if x < 0:
            return 0
        i = x >> SHIFT
        if i >= top:
            return size[c]
        t = table[c]
        low, high = t[i], t[i + 1]
        y = Y[c]
        while low < high:
            mid = (low + high) >> 1
            if y[mid] <= x:
                low = mid + 1
            else:
                high = mid
        return low

    def cost(group, t):  # group は（色、off）のリスト
        result = 0
        for c, off in group:
            x = t + off
            k = count(c, x)
            s = total[c]
            result += x * k - s[k] + s[-1] - s[k] - x * (size[c] - k)
        return result

    middle = [y[(len(y) - 1) // 2] for y in Y]
    alone = [cost([(c, 0)], middle[c]) for c in range(C)]
    colors = sorted(range(C), key=middle.__getitem__)
    best = [1 << 60]

    def search(used, off, blocks, now, rest):
        # blocks は、かたまり（t、人数、group、コスト）のリスト
        if len(blocks) and used == (1 << C) - 1:
            best[0] = min(best[0], now)
            return
        for c in colors:
            if used >> c & 1:
                continue
            t, n, group, w = middle[c] - off, size[c], [(c, off)], alone[c]
            left = len(blocks)
            z = now
            while left and blocks[left - 1][0] > t:
                left -= 1
                t2, n2, group2, w2 = blocks[left]
                z -= w2
                n += n2
                group = group2 + group
                low, high = t - 1, t2  # low では足りず、high では足りる
                while high - low > 1:
                    mid = (low + high) >> 1
                    k = 0
                    for d, o in group:
                        k += count(d, mid + o)
                    if 2 * k >= n:
                        high = mid
                    else:
                        low = mid
                t = high
                w = cost(group, t)
            z += w
            if z + rest - alone[c] < best[0]:
                search(used | 1 << c, off + size[c], blocks[:left] + [(t, n, group, w)], z, rest - alone[c])

    search(0, 0, [], 0, sum(alone))
    print(best[0])


main()
```

計算量：O(N log N + 8! × （中央値の計算）)

## 間違えやすいところ

- 色の順番を、中央値の順と決めてしまうと、間違えることがあります。

## 覚えておきたいこと

順番が 8! 通りなら全部試す。「減らない」という条件の最小化は、**逆になったらかたまりを合わせて中央値を取り直す**。

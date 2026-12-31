# ABC249 G - Xor Cards

[問題ページ](https://atcoder.jp/contests/abc249/tasks/abc249_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：AとBをつなげて基底を作る**

## 問題の要約

N 枚のカードの表は A_i、裏は B_i です。1枚以上選んで、表の XOR を K 以下にするとき、裏の XOR の最大値を求めてください（できなければ −1）。

- N ≤ 1000、値は 2^30 未満

## 考え方

### K 以下を分ける

表の XOR が K 以下 ⇔ 次のどちらか

- K と全く同じ
- あるビット i まで K と同じで、K のビット i が 1 なのに、表の XOR は 0（それより下のビットは何でもよい）

全部で31通り以下の場合に分け、それぞれで「**上のビットが決まった値で、下は自由**」という条件にします。

### 基底

i より下のビットは何でもよいので、`A >> i` と B をつなげた1つの数 `(A >> i) << 30 | B` を考えます。これらの**基底**（XOR で作れるものを、少ない数で表したもの）を作り、上のビットから順に、

- A の部分は、目標の値に合わせる（合わせられなければ、この場合は無理）
- B の部分は、できるだけ 1 にする

と決めれば、B の最大値が求まります。

### 1枚以上

答えが 0 になったとき、「1枚も選ばない」だけでできている可能性があります。

- カードの XOR が独立でない（ほかのカードで作れるカードがある）なら、何枚か選んで 0 が作れるので大丈夫
- 独立なら、「B の XOR が 0 で、A の XOR が 0 でない」ものの中で、A が一番小さいものを調べ、K 以下なら 0、そうでなければ −1

## 小さい例で確認

入力
```text
2 2
1 3
2 5
```

出力
```text
5
```

両方選ぶと表が 3 で K を超えます。2枚目だけで 5 です。

## コード

```python
import sys
input = sys.stdin.readline


def make_basis(vectors):
    basis = {}  # 一番上のビット → 数
    for x in vectors:
        while x > 0:
            h = x.bit_length()
            if h not in basis:
                basis[h] = x
                break
            x ^= basis[h]
    return basis


def main():
    N, K = map(int, input().split())
    cards = [tuple(map(int, input().split())) for _ in range(N)]
    basis = make_basis([(a << 30) | b for a, b in cards])
    independent = len(basis) == N
    # 少ない数のカードに置きかえる
    cards = [(x >> 30, x & (1 << 30) - 1) for x in basis.values()]

    best = -1
    cases = [(0, K)]  # (自由な下のビットの数, 上の部分の目標)
    for i in range(30):
        if K >> i & 1:
            cases.append((i, (K >> i) ^ 1))
    for i, goal in cases:
        b = make_basis([(a >> i) << 30 | y for a, y in cards])
        x = 0
        for h in range(60, 0, -1):
            now = x >> (h - 1) & 1
            want = goal >> (h - 31) & 1 if h > 30 else 1
            if now != want and h in b:
                x ^= b[h]
        if x >> 30 == goal:
            best = max(best, x & (1 << 30) - 1)

    if best == 0 and independent:
        # 1 枚以上選んで、裏が 0 になるものの中で、表の最小を調べる
        b = make_basis([y << 30 | a for a, y in cards])
        zero = [x for h, x in b.items() if h <= 30]
        if not zero or min(zero) > K:
            best = -1
    print(best)


main()
```

計算量：O(N × 60 + 31 × 60²)

## 間違えやすいところ

- 「1枚以上」の条件を忘れると、−1 と答えるべきときに 0 と答えてしまいます。

## 覚えておきたいこと

XOR の条件が2つあるときは、**2つの数をつなげて1つの基底**を作り、上のビットから決める。

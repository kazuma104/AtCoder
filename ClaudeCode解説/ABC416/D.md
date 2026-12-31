# ABC416 D - Match, Mod, Minimize 2

[問題ページ](https://atcoder.jp/contests/abc416/tasks/abc416_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：余りを取るときに引かれる回数を最大にする**

## 問題の要約

数列 A, B と M があります。A を自由に並べ替えて、`Σ ((A_i + B_i) mod M)` を最小にしてください（N の合計は 3×10^5 以下）。

- 0 ≤ A_i, B_i < M

## 考え方

A_i も B_i も M より小さいので、`A_i + B_i` は 2M より小さいです。だから、`mod M` は、

- 和が M 以上なら、M を**1回引く**
- M より小さければ、そのまま

という意味です。引く前の合計は、並べ方によらず `ΣA + ΣB` です。だから、「**和が M 以上になる組の個数**」を最大にすればよいです。

### 組の作り方

A を小さい順、B を大きい順に並べます。大きい B から順に、「和が M 以上になる、一番小さい A」と組にします。大きい B は小さい A で済むので、大きい A を後のために残せます。

A の場所は前に進むだけなので、並べた後は1回通るだけです。

## 小さい例で確認

入力
```text
2
3 6
3 1 4
2 0 1
1 1000000000
999999999
999999999
```

出力
```text
5
999999998
```

1つ目は 4 と 2 を組にして、11 − 6 = 5 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        A = sorted(data[p + 2:p + 2 + N])
        B = sorted(data[p + 2 + N:p + 2 + 2 * N], reverse=True)
        p += 2 + 2 * N
        total = sum(A) + sum(B)
        j = 0  # 次に使う A
        for b in B:
            while j < N and A[j] + b < M:
                j += 1
            if j == N:
                break
            total -= M
            j += 1
        print(total)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 大きい A と大きい B を組にすると、もったいないです。

## 覚えておきたいこと

`mod` の合計は、**「M を何回引けるか」**に直す。

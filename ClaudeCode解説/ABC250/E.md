# ABC250 E - Prefix Equality

[問題ページ](https://atcoder.jp/contests/abc250/tasks/abc250_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：集合をランダムな数のXORで表す**

## 問題の要約

数列 A の先頭 x 個に出てくる値の集合と、B の先頭 y 個に出てくる値の集合が同じかどうかを答えてください（質問は Q 個）。

- N, Q ≤ 2×10^5

## 考え方

集合を毎回くらべるのは大変なので、集合を**1つの数（ハッシュ）**で表します。

- 値ごとに、大きなランダムの数を決めておく
- 集合のハッシュ = 中の値のランダムの数を全部 XOR したもの

先頭から順に見ていき、**初めて出てきた値**のときだけ XOR します。これで、先頭 x 個の集合のハッシュが全部求まります。

集合が同じならハッシュも同じで、違う集合が偶然同じハッシュになる確率は、60ビットの数を使えば、ほとんど 0 です。

## 小さい例で確認

入力
```text
3
1 2 2
2 1 3
2
2 2
3 3
```

出力
```text
Yes
No
```

どちらも {1, 2} です。2つ目は {1,2} と {1,2,3} です。

## コード

```python
import sys
import random
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
rand = {x: random.getrandbits(60) for x in set(A + B)}


def prefix_hash(values):
    seen = set()
    result = [0]
    h = 0
    for x in values:
        if x not in seen:
            seen.add(x)
            h ^= rand[x]
        result.append(h)
    return result


hash_a = prefix_hash(A)
hash_b = prefix_hash(B)
for _ in range(int(input())):
    x, y = map(int, input().split())
    print("Yes" if hash_a[x] == hash_b[y] else "No")
```

計算量：O(N + Q)

## 間違えやすいところ

- 値そのものを XOR すると、違う集合が同じになりやすく（1 XOR 2 = 3 など）、間違えます。

## 覚えておきたいこと

集合が同じかどうかは、**ランダムな数の XOR（ハッシュ）**でくらべる。

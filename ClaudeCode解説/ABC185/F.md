# ABC185 F - Range Xor Query

[問題ページ](https://atcoder.jp/contests/abc185/tasks/abc185_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：BITはXORでも使える**

## 問題の要約

数列の1か所に XOR する操作と、区間全体の XOR を答える質問を処理してください。

- N, Q ≤ 3×10^5

## 考え方

区間の合計を求める **BIT**（フェニック木）を使います。足し算の代わりに XOR を使っても、同じように動きます。

同じ数を2回 XOR すると 0 に戻るので、

```
l〜r の XOR = (1〜r の XOR) xor (1〜l−1 の XOR)
```

です。

最初の数列は、1つずつ追加するのではなく、「自分の値を親に渡す」方法で O(N) で作れます。

操作が多いので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
3 3
1 2 3
2 1 3
1 2 1
2 2 3
```

出力
```text
0
0
```

1^2^3 = 0。2 が 3 になり、3^3 = 0 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    tree = [0] + data[2:2 + N]
    for i in range(1, N + 1):  # 親に渡す
        p = i + (i & -i)
        if p <= N:
            tree[p] ^= tree[i]

    out = []
    pos = 2 + N
    for _ in range(Q):
        t, x, y = data[pos], data[pos + 1], data[pos + 2]
        pos += 3
        if t == 1:
            while x <= N:
                tree[x] ^= y
                x += x & -x
        else:
            result = 0
            while y > 0:
                result ^= tree[y]
                y -= y & -y
            x -= 1
            while x > 0:
                result ^= tree[x]
                x -= x & -x
            out.append(result)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 操作 1 は「置き換え」ではなく「XOR する」です。

## 覚えておきたいこと

BIT は足し算だけでなく、**元に戻せる計算**（XOR など）で使える。

# ABC484 F - Make them monochrome

[問題ページ](https://atcoder.jp/contests/abc484/tasks/abc484_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「まだない / 1種類だけ / 2種類以上」をセグメント木で持つ**

## 問題の要約

数列 A（値は −1 か正の整数）に、「A_i を x に変える」「A_l 〜 A_r の −1 を好きな正の整数に変えて、全部を同じにできるかを答える」を、Q 回行ってください。

- N, Q ≤ 3×10^5

## 考え方

−1 は何にでもなれるので、**−1 以外の値が 1 種類以下**なら Yes です。

区間ごとに、次の 3 つのどれかを持ちます。

- `-1`：−1 以外の値がない
- `v`（正の整数）：−1 以外は、全部 v
- `0`：違う値が 2 種類以上ある

2 つの区間を合わせると、

- 片方が −1 なら、もう片方
- 同じ値なら、その値
- それ以外は 0

これを**セグメント木**にのせます。答えは、合わせた結果が 0 でなければ Yes です。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 4
-1 2 3
2 1 2
2 1 3
1 3 2
2 1 3
```

出力
```text
Yes
No
Yes
```

3 番目を 2 に変えると、2 だけになります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    size = 1 << N.bit_length()
    tree = [-1] * (2 * size)
    tree[size:size + N] = data[2:2 + N]
    for v in range(size - 1, 0, -1):
        a, b = tree[2 * v], tree[2 * v + 1]
        tree[v] = b if a == -1 else a if b == -1 or a == b else 0
    out = []
    for q in range(2 + N, 2 + N + 3 * Q, 3):
        t, l, r = data[q], data[q + 1], data[q + 2]
        if t == 1:
            v = l - 1 + size
            tree[v] = r
            v >>= 1
            while v:
                a, b = tree[2 * v], tree[2 * v + 1]
                tree[v] = b if a == -1 else a if b == -1 or a == b else 0
                v >>= 1
        else:
            l += size - 1
            r += size
            x = -1
            while l < r:
                if l & 1:
                    b = tree[l]
                    x = b if x == -1 else x if b == -1 or x == b else 0
                    l += 1
                if r & 1:
                    r -= 1
                    b = tree[r]
                    x = b if x == -1 else x if b == -1 or x == b else 0
                l >>= 1
                r >>= 1
            out.append("Yes" if x else "No")
    print("\n".join(out))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 全部が −1 の区間も Yes です。

## 覚えておきたいこと

区間の性質は、**「2つの区間を合わせられる形」**で持てば、セグメント木で答えられる。

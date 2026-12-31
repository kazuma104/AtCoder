# ABC470 D - Inverse and Swap

[問題ページ](https://atcoder.jp/contests/abc470/tasks/abc470_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順列と逆順列を両方持ち、役割を入れかえる**

## 問題の要約

順列 P に、「P_x と P_y を入れかえる」「P を逆順列に置きかえる」を合わせて Q 回行います。最後の P を求めてください。

- N, Q ≤ 5×10^5

## 考え方

**逆順列**とは、「値 i が、どの場所にあるか」を並べたものです。逆順列の逆順列は、もとの順列です。

そこで、P と逆順列 R の**両方**を、いつも持っておきます。

- 種類 2：P と R の名前を入れかえるだけ（O(1)）
- 種類 1：P_x と P_y を入れかえる。R では、値 P_x と P_y の場所が入れかわるので、`R[P_x]` と `R[P_y]` を入れかえる

## 小さい例で確認

入力
```text
3 3
2 3 1
1 1 2
2
1 2 3
```

出力
```text
3 1 2
```

(3, 2, 1) → 逆順列も (3, 2, 1) → (3, 1, 2) です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    P = [0] + data[2:2 + N]
    R = [0] * (N + 1)
    for i in range(1, N + 1):
        R[P[i]] = i
    p = 2 + N
    for _ in range(Q):
        if data[p] == 1:
            x, y = data[p + 1], data[p + 2]
            p += 3
            a, b = P[x], P[y]
            P[x], P[y] = b, a
            R[a], R[b] = y, x
        else:
            p += 1
            P, R = R, P
    print(*P[1:])


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 種類 2 で毎回作り直すと、O(N Q) になります。

## 覚えておきたいこと

逆順列が必要なら、**両方を持って、名前だけを入れかえる**。

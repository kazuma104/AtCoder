# ABC340 E - Mancala 2

[問題ページ](https://atcoder.jp/contests/abc340/tasks/abc340_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：何周分かを全体に、余りを範囲に足す**

## 問題の要約

N 個の箱が輪の形に並んでいます。「箱 B のボールを全部取り出し、次の箱から1個ずつ順に入れていく」を M 回行った後の、全部の箱の個数を求めてください。

- N, M ≤ 2×10^5、A_i ≤ 10^9

## 考え方

取り出したボールが k 個のとき、

- 全部の箱に `k // N` 個ずつ入る
- 残りの `k % N` 個は、B の次の箱から順に1個ずつ入る（輪なので、終わりをこえたら先頭にもどる）

だから、必要なのは「範囲に足す」「1か所の値を知る」「1か所を 0 にする」です。**BIT** に差分を持たせれば、どれも O(log N) です。

全体に足す分は、1つの変数にまとめておきます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 3
1 2 3 4 5
2 4 0
```

出力
```text
0 4 2 7 2
```

箱2の3個は 3, 4, 0 へ、箱4の6個は1周と1個、箱0は4個です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    base = data[2:2 + N]  # 範囲に足す分をのぞいた値
    bit = [0] * (N + 2)
    every = 0  # 全部の箱に足す分

    def add(i, x):
        i += 1
        while i <= N:
            bit[i] += x
            i += i & -i

    def value(i):
        s = base[i] + every
        i += 1
        while i:
            s += bit[i]
            i &= i - 1
        return s

    for b in data[2 + N:]:
        k = value(b)
        base[b] -= k  # 0 にする
        every += k // N
        rest = k % N
        l = b + 1
        r = b + 1 + rest  # [l, r) に 1 ずつ
        if r <= N:
            add(l, 1)
            add(r, -1)
        else:
            add(l, 1)
            add(0, 1)
            add(r - N, -1)
    print(*[value(i) for i in range(N)])


main()
```

計算量：O(N + M log N)

## 間違えやすいところ

- 1周以上回ると、取り出した箱にもボールが入ります。先に 0 にしてから足します。

## 覚えておきたいこと

「順番に1個ずつ配る」は、**何周分かと余り**に分けて、範囲に足す。

# ABC261 E - Many Operations

[問題ページ](https://atcoder.jp/contests/abc261/tasks/abc261_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部0のときと全部1のときを持つ**

## 問題の要約

X に対する N 個の操作（and / or / xor）があります。C から始めて、「操作1」「操作1,2」「操作1,2,3」… を順に、続けて行ったときの、それぞれの後の X を出力してください。

- N ≤ 2×10^5

## 考え方

そのまま行うと N² 回の操作になります。

and, or, xor は、**ビットごとに別々**に計算できます。1つのビットに対する「操作1〜i をまとめたもの」は、

- 0 から始めたら何になるか
- 1 から始めたら何になるか

の2つだけで決まります。

そこで、全部のビットが 0 の数 `zero` と、全部のビットが 1 の数 `one` に、操作を順に行っていきます。すると、今の X に「操作1〜i」をまとめて行った結果は、

```
(X のビットが 1 の所は one、0 の所は zero)
= (X and one) or (not X and zero)
```

## 小さい例で確認

入力
```text
3 5
1 6
2 3
3 1
```

出力
```text
4
7
6
```

5 and 6 = 4 → (4 and 6) or 3 = 7 → ((7 and 6) or 3) xor 1 = 6 です。

## コード

```python
import sys
input = sys.stdin.readline

N, X = map(int, input().split())
FULL = (1 << 30) - 1
zero, one = 0, FULL
out = []
for _ in range(N):
    t, a = map(int, input().split())
    if t == 1:
        zero &= a
        one &= a
    elif t == 2:
        zero |= a
        one |= a
    else:
        zero ^= a
        one ^= a
    X = (X & one) | ((FULL ^ X) & zero)
    out.append(X)
print("\n".join(map(str, out)))
```

計算量：O(N)

## 間違えやすいところ

- X は毎回 C にもどるのではなく、前の結果から続きます。

## 覚えておきたいこと

ビットごとの操作は、「**0 だったら**」「**1 だったら**」の2つでまとめられる。

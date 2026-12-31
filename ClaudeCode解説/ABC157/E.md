# ABC157 E - Simple String Queries

[問題ページ](https://atcoder.jp/contests/abc157/tasks/abc157_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字の種類を持つセグメント木**

## 問題の要約

文字列 S に対して、「i 文字目を c に変える」「l〜r 文字目に何種類の文字があるか答える」という質問を処理してください。

- N ≤ 5×10^5、Q ≤ 2×10^4

## 考え方

文字の種類の集合を、26桁の2進数で表します。a があれば 1 桁目が 1、b があれば 2 桁目が 1、……です。

集合を合わせるのは **OR** です。区間の OR をすぐに求め、1か所の変更もできるように、**セグメント木**を使います。

セグメント木は、2つずつまとめた結果を積み上げた木です。区間は、まとめた結果を最大でも約40個使えば作れるので、1回の質問がとても速く済みます。

答えは、OR の結果の 1 の個数です。

## 小さい例で確認

入力
```text
5
abbca
3
2 1 3
1 2 c
2 2 5
```

出力
```text
2
3
```

最初は {a,b} で2種類。変更後の2〜5文字目は c,b,c,a で3種類です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
S = input().strip()

SIZE = 1
while SIZE < N:
    SIZE *= 2
tree = [0] * (2 * SIZE)
for i, c in enumerate(S):
    tree[SIZE + i] = 1 << (ord(c) - 97)
for i in range(SIZE - 1, 0, -1):
    tree[i] = tree[2 * i] | tree[2 * i + 1]

for _ in range(int(input())):
    kind, x, y = input().split()
    if kind == "1":
        i = SIZE + int(x) - 1
        tree[i] = 1 << (ord(y) - 97)
        i //= 2
        while i > 0:  # 上に向かって計算し直す
            tree[i] = tree[2 * i] | tree[2 * i + 1]
            i //= 2
    else:
        l = SIZE + int(x) - 1
        r = SIZE + int(y)  # r は含まない
        result = 0
        while l < r:
            if l % 2 == 1:
                result |= tree[l]
                l += 1
            if r % 2 == 1:
                r -= 1
                result |= tree[r]
            l //= 2
            r //= 2
        print(bin(result).count("1"))
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 累積和は、途中で文字が変わると作り直しになってしまいます。

## 覚えておきたいこと

「1か所の変更」と「区間のまとめ」の両方があるなら、**セグメント木**。

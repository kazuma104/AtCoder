# ABC351 F - Double Sum

[問題ページ](https://atcoder.jp/contests/abc351/tasks/abc351_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左にある小さい数の、個数と合計**

## 問題の要約

数列 A について、i < j の全部の組の `max(A_j − A_i, 0)` の合計を求めてください。

- N ≤ 4×10^5

## 考え方

j を左から順に見ます。j の分は、左にある「A_j より小さいもの」だけが関係し、

```
（その個数） × A_j − （その合計）
```

です。

「今までに見た中で、A_j より小さいものの個数と合計」は、値を小さい順の番号に直し（座標圧縮）、2つの **BIT** で求めます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
2 5 3
```

出力
```text
4
```

(5 − 2) + (3 − 2) = 4 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, A = data[0], data[1:]
    number = {a: i + 1 for i, a in enumerate(sorted(set(A)))}
    M = len(number)
    count = [0] * (M + 1)
    total = [0] * (M + 1)
    ans = 0
    for a in A:
        k = number[a]
        c = s = 0
        i = k - 1
        while i:
            c += count[i]
            s += total[i]
            i &= i - 1
        ans += c * a - s
        i = k
        while i <= M:
            count[i] += 1
            total[i] += a
            i += i & -i
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ値は差が 0 なので、足しても足さなくても同じです。

## 覚えておきたいこと

「左にある、自分より小さいもの」は、**BIT に個数と合計**を入れて数える。

# ABC437 C - Reindeer and Sleigh 2

[問題ページ](https://atcoder.jp/contests/abc437/tasks/abc437_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：乗せると、重さと力の両方の分だけ損をする**

## 問題の要約

トナカイ i は重さ W_i、力 P_i です。「引く」か「乗る」を選び、引くトナカイの力の合計が、乗るトナカイの重さの合計以上でなければなりません。最大で何匹乗れますか（N の合計は 3×10^5 以下）。

## 考え方

最初は全員が引くとします。余裕は `ΣP` です。

トナカイ i を乗せると、引く力が P_i 減り、重さが W_i 増えるので、余裕は `W_i + P_i` 減ります。

余裕が 0 以上の間、できるだけ多く乗せるには、**`W_i + P_i` の小さい順**に乗せればよいです。

## 小さい例で確認

入力
```text
2
3
1 5
2 4
9 1
2
3 1
3 1
```

出力
```text
1
0
```

1つ目は余裕が 10 で、損は 6, 6, 10 なので、1匹だけ乗れます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        W = data[p + 1:p + 1 + 2 * N:2]
        P = data[p + 2:p + 2 + 2 * N:2]
        p += 1 + 2 * N
        rest = sum(P)
        ans = 0
        for cost in sorted([w + q for w, q in zip(W, P)]):
            rest -= cost
            if rest < 0:
                break
            ans += 1
        print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 重さの小さい順に乗せるのは、まちがいです。力の強いトナカイは引いた方がよいです。

## 覚えておきたいこと

2つのグループに分ける問題は、**全員を片方に入れてから、移したときの損**の小さい順。

# ABC458 F - Critical Misread

[問題ページ](https://atcoder.jp/contests/abc458/tasks/abc458_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：禁止された文字列の、どこまで来ているかを状態にする**

## 問題の要約

英小文字の長さ N の文字列で、K 個の文字列 S_i のどれも部分文字列（続いた部分）として含まないものの個数を、998244353 で割った余りで求めてください。

- N ≤ 10^9、K ≤ 10、|S_i| ≤ 10

## 考え方

文字列を左から作るとき、覚えておくべきなのは、「今の最後の部分が、どれかの S_i の**先頭の部分**と、どこまで同じか」だけです。

状態は、S_i の先頭の部分（空も入れて 101 個以下）です。文字 c を加えたとき、「（今の状態 + c）の後ろの部分で、状態の中にある一番長いもの」が、次の状態です（**エイホ–コラシック法**と同じ考え方）。

後ろの部分に S_i を含んだら、だめです。

### N が大きい

「状態 s から t へ移る文字の個数」を**行列**にすると、N 文字の個数は、行列の N 乗で求まります。2乗をくり返せば、30 回くらいの掛け算で済みます。

numpy で行列を掛けるとき、足す途中で 64 ビットをこえないように、片方を上の桁と下の桁に分けます。

## 小さい例で確認

入力
```text
2 1
ab
```

出力
```text
675
```

26 × 26 − 1 です。

## コード

```python
import numpy as np

MOD = 998244353
N, K = map(int, input().split())
S = [input().strip() for _ in range(K)]
states = sorted({s[:i] for s in S for i in range(len(s))} | {""})
index = {s: i for i, s in enumerate(states)}
n = len(states)
M = np.zeros((n, n), dtype=np.int64)
for s in states:
    for c in "abcdefghijklmnopqrstuvwxyz":
        t = s + c
        if any(t.endswith(x) for x in S):
            continue
        while t not in index:  # 先頭を削って、状態にあるものを探す
            t = t[1:]
        M[index[s], index[t]] += 1


def times(A, B):
    high, low = A >> 15, A & 32767
    return ((high @ B % MOD << 15) + low @ B) % MOD


now = np.zeros((1, n), dtype=np.int64)
now[0, index[""]] = 1
while N:
    if N & 1:
        now = times(now, M)
    M = times(M, M)
    N >>= 1
print(int(now.sum() % MOD))
```

計算量：O(状態³ × log N)

## 間違えやすいところ

- 加えた後の文字列の**途中まで**の後ろの部分に、短い S_i が隠れていることがあります。

## 覚えておきたいこと

「含まない文字列」の数え上げは、**禁止文字列にどこまで一致しているか**を状態にして、N が大きければ行列のべき乗。

# ABC379 C - Sowing Stones

[問題ページ](https://atcoder.jp/contests/abc379/tasks/abc379_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右から順に、空きの数を数える**

## 問題の要約

N 個のマスのうち M 個のマス X_i に、A_i 個ずつ石があります。石を1つ右のマスへ動かす操作で、全部のマスを1個ずつにする最小の回数を求めてください（できなければ −1）。

- N ≤ 2×10^9、M ≤ 2×10^5

## 考え方

### できる条件

石は右にしか動けません。だから、

- 石の合計がちょうど N 個
- どのマスまで見ても、そこまでの石の個数が、マスの個数以上

が必要です。2つ目は、X を小さい順に並べて、次の石のマス X_{i+1} の1つ前（X_{i+1} − 1 個のマス）を、それまでの石で埋められるかを調べればよいです。

### 回数

石をどう動かしても、合計の回数は、

```
（行き先の番号の合計） − （元の番号の合計）
= N (N + 1) / 2 − Σ X_i A_i
```

で、いつも同じです。

## 小さい例で確認

入力
```text
5 2
1 4
3 2
```

出力
```text
4
```

15 − (3 + 8) = 4 です。

## コード

```python
N, M = map(int, input().split())
X = list(map(int, input().split()))
A = list(map(int, input().split()))
stones = 0  # 今までの石の個数
ok = True
for x, a in sorted(zip(X, A)):
    if stones < x - 1:  # 1 〜 x-1 を埋められない
        ok = False
        break
    stones += a
if ok and stones == N:
    print(N * (N + 1) // 2 - sum(x * a for x, a in zip(X, A)))
else:
    print(-1)
```

計算量：O(M log M)

## 間違えやすいところ

- X は小さい順に与えられるとは限りません。

## 覚えておきたいこと

1つずつ動かす回数の合計は、**番号の合計の差**で求まる。

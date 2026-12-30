# ABC402 E - Payment Required

[問題ページ](https://atcoder.jp/contests/abc402/tasks/abc402_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りのお金と、解けていない問題の集合**

## 問題の要約

N 問のコンテストで、問題 i は得点 S_i、提出1回が C_i 円、正解の確率は P_i % です。所持金 X 円で、結果を見ながら次の提出を選ぶとき、得点の合計の期待値の最大を求めてください。

- N ≤ 8、X ≤ 5000

## 考え方

これから先の期待値は、「残りのお金」と「まだ解けていない問題の集合」だけで決まります。

`f[x][T]` = 残りが x 円、解けていない問題の集合が T のときの、これから取れる得点の期待値の最大

問題 i ∈ T に提出すると（C_i ≤ x）、

```
（正解） P × ( S_i + f[x − C_i][T − i] )  +  （不正解） (1 − P) × f[x − C_i][T]
```

全部の i の中の最大です（提出しないなら 0）。お金は必ず減るので、x の小さい順に計算できます。

`5000 × 256 × 8` = 1000万回です。集合についてまとめて numpy で計算します。

## 小さい例で確認

入力
```text
1 10
100 5 50
```

出力
```text
75.0
```

2回提出できます。50 + 25 = 75 です。

## コード

```python
import numpy as np

N, X = map(int, input().split())
problems = []
for i in range(N):
    s, c, p = map(int, input().split())
    # 問題 i がまだ解けていない集合の番号
    masks = np.array([T for T in range(1 << N) if T >> i & 1])
    problems.append((s, c, p / 100, masks, masks ^ (1 << i)))
f = np.zeros((X + 1, 1 << N))
for x in range(X + 1):
    now = f[x]
    for s, c, p, masks, solved in problems:
        if c <= x:
            before = f[x - c]
            value = p * (s + before[solved]) + (1 - p) * before[masks]
            now[masks] = np.maximum(now[masks], value)
print(f[X, -1])
```

計算量：O(X × 2^N × N)

## 間違えやすいところ

- 「割合のよい順に提出」のような決め方では、残りのお金を使い切れないことがあります。

## 覚えておきたいこと

結果を見ながら選ぶ問題は、**「これからの期待値」を、残りの状態から順に**求める。

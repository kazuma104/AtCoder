# ABC253 B - Distance Between Tokens

[問題ページ](https://atcoder.jp/contests/abc253/tasks/abc253_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つの場所の距離**

## 問題の要約

マス目に駒 `o` がちょうど 2 つあります。1 つを上下左右に動かして、もう 1 つと同じマスに着くまでの最小の回数を求めてください。

## 考え方

障害物はないので、縦の差と横の差を足したもの（マンハッタン距離）が答えです。先に 2 つの `o` の場所を探します。

## 小さい例で確認

入力
```text
2 3
--o
o--
```

出力
```text
3
```

縦に 1、横に 2 です。

## コード

```python
H, W = map(int, input().split())
P = []
for i in range(H):
    S = input()
    for j in range(W):
        if S[j] == "o":
            P.append((i, j))
(a, b), (c, d) = P
print(abs(a - c) + abs(b - d))
```

計算量：O(HW)

## 間違えやすいところ

- 2 つが同じ行にあることもあります。

## 覚えておきたいこと

上下左右の最短は**縦の差 + 横の差**。

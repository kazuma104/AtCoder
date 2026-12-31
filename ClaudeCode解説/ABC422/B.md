# ABC422 B - Looped Rope

[問題ページ](https://atcoder.jp/contests/abc422/tasks/abc422_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：となりの黒を数える**

## 問題の要約

H×W の白黒のマス目で、どの黒いマスも、上下左右の黒いマスの数が 2 か 4 なら `Yes`、違えば `No` を出力してください。

- H, W ≤ 20

## 考え方

黒いマスごとに、4 つの方向を調べて数えます。まわりを白で囲んでおくと、範囲の外を気にしなくて済みます。

## 小さい例で確認

入力
```text
3 3
###
#.#
###
```

出力
```text
Yes
```

どの黒も、となりに 2 つあります。

## コード

```python
H, W = map(int, input().split())
S = ["." * (W + 2)] + ["." + input() + "." for _ in range(H)] + ["." * (W + 2)]
ok = True
for i in range(1, H + 1):
    for j in range(1, W + 1):
        if S[i][j] == "#":
            c = [S[i - 1][j], S[i + 1][j], S[i][j - 1], S[i][j + 1]].count("#")
            if c != 2 and c != 4:
                ok = False
print("Yes" if ok else "No")
```

計算量：O(HW)

## 間違えやすいところ

- 白いマスは調べません。

## 覚えておきたいこと

まわりを囲むと、**はしの場合分けがいらない**。

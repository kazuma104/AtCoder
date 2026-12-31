# ABC437 B - Tombola

[問題ページ](https://atcoder.jp/contests/abc437/tasks/abc437_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ごとに数えて最大**

## 問題の要約

H×W のマス目に違う整数が書かれています。N 個の数が呼ばれます。1 つの行に含まれる、呼ばれた数の個数の最大を求めてください。

## 考え方

呼ばれた数を集合にし、行ごとに含まれる個数を数えて、最大を取ります。

## 小さい例で確認

入力
```text
2 3 3
1 2 3
4 5 6
2
6
4
```

出力
```text
2
```

2 行目に 4 と 6 があります。

## コード

```python
H, W, N = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
B = {int(input()) for _ in range(N)}
print(max(sum(a in B for a in r) for r in A))
```

計算量：O(HW + N)

## 間違えやすいところ

- 全体の個数ではなく、1 行の中の個数です。

## 覚えておきたいこと

含まれるかをたくさん調べるときは**集合**。

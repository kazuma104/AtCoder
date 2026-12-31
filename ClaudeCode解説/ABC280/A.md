# ABC280 A - Pawn on a Grid

[問題ページ](https://atcoder.jp/contests/abc280/tasks/abc280_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：# を数える**

## 問題の要約

H×W のマス目の、`#` の個数を求めてください。

## 考え方

行ごとに数えて足します。

## 小さい例で確認

入力
```text
3 5
#....
.....
.##..
```

出力
```text
3
```

1 + 0 + 2 です。

## コード

```python
H, W = map(int, input().split())
print(sum(input().count("#") for _ in range(H)))
```

計算量：O(HW)

## 間違えやすいところ

- 行の数だけ読みます。

## 覚えておきたいこと

個数は `count`。

# ABC255 A - You should output ARC, though this is ABC.

[問題ページ](https://atcoder.jp/contests/abc255/tasks/abc255_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：表から取り出す**

## 問題の要約

2×2 の表と、行 R、列 C があります。その場所の数を出力してください。

## 考え方

表をリストのリストに入れ、`A[R−1][C−1]` を出力します。

## 小さい例で確認

入力
```text
1 2
1 0
0 1
```

出力
```text
0
```

1 行目の 2 列目です。

## コード

```python
R, C = map(int, input().split())
A = [input().split() for _ in range(2)]
print(A[R - 1][C - 1])
```

計算量：O(1)

## 間違えやすいところ

- 行と列を逆にしないようにします。

## 覚えておきたいこと

表は `A[行][列]`。

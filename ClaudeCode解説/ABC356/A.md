# ABC356 A - Subsegment Reverse

[問題ページ](https://atcoder.jp/contests/abc356/tasks/abc356_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一部だけ逆にする**

## 問題の要約

`1, 2, …, N` の、L 番目から R 番目までを逆の順にして出力してください。

## 考え方

3 つの部分に分けて作ります。真ん中は `range(R, L − 1, −1)` です。

## 小さい例で確認

入力
```text
5 2 3
```

出力
```text
1 3 2 4 5
```

2 と 3 が入れかわります。

## コード

```python
N, L, R = map(int, input().split())
print(*range(1, L), *range(R, L - 1, -1), *range(R + 1, N + 1))
```

計算量：O(N)

## 間違えやすいところ

- L = R のときは、何も変わりません。

## 覚えておきたいこと

`*` を何回も使うと、いくつかの列を続けて出力できる。

# ABC454 A - Closed interval

[問題ページ](https://atcoder.jp/contests/abc454/tasks/abc454_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両はしを含む個数**

## 問題の要約

L 以上 R 以下の整数の個数を求めてください。

## 考え方

`R − L + 1` です。

## 小さい例で確認

入力
```text
3 7
```

出力
```text
5
```

3, 4, 5, 6, 7 です。

## コード

```python
L, R = map(int, input().split())
print(R - L + 1)
```

計算量：O(1)

## 間違えやすいところ

- `R − L` だと 1 つ足りません。

## 覚えておきたいこと

両はしを含む個数は**差 + 1**。

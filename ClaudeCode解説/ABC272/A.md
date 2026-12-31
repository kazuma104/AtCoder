# ABC272 A - Integer Sum

[問題ページ](https://atcoder.jp/contests/abc272/tasks/abc272_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：合計**

## 問題の要約

N 個の整数の合計を求めてください。

## 考え方

`sum` で足します。

## 小さい例で確認

入力
```text
3
2 7 2
```

出力
```text
11
```

2 + 7 + 2 です。

## コード

```python
N = int(input())
print(sum(map(int, input().split())))
```

計算量：O(N)

## 間違えやすいところ

- 整数に直してから足します。

## 覚えておきたいこと

合計は `sum`。

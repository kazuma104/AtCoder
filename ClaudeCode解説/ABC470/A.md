# ABC470 A - Fizz

[問題ページ](https://atcoder.jp/contests/abc470/tasks/abc470_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3の倍数だけ変える**

## 問題の要約

1 から N まで 1 行ずつ、3 の倍数なら `Fizz`、違えばその数を出力してください。

## 考え方

3 で割った余りが 0 かを調べます。

## 小さい例で確認

入力
```text
4
```

出力
```text
1
2
Fizz
4
```

3 だけ変わります。

## コード

```python
for i in range(1, int(input()) + 1):
    print("Fizz" if i % 3 == 0 else i)
```

計算量：O(N)

## 間違えやすいところ

- N も含めます。

## 覚えておきたいこと

倍数は**余りが 0**。

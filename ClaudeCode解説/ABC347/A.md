# ABC347 A - Divisible

[問題ページ](https://atcoder.jp/contests/abc347/tasks/abc347_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：倍数だけ割る**

## 問題の要約

列 A の中の K の倍数だけを、K で割って出力してください。

## 考え方

余りが 0 のものだけを選び、`//` で割ります。もとが小さい順なので、結果も小さい順です。

## 小さい例で確認

入力
```text
5 2
2 5 6 7 10
```

出力
```text
1 3 5
```

2, 6, 10 を 2 で割ります。

## コード

```python
N, K = map(int, input().split())
print(*[a // K for a in map(int, input().split()) if a % K == 0])
```

計算量：O(N)

## 間違えやすいところ

- `/` だと `1.0` のように出力されてしまいます。

## 覚えておきたいこと

選びながら計算するのは `[式 for x in 列 if 条件]`。

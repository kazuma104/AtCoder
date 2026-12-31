# ABC273 A - A Recursive Function

[問題ページ](https://atcoder.jp/contests/abc273/tasks/abc273_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：階乗**

## 問題の要約

`f(0) = 1`、`f(k) = k × f(k − 1)` です。f(N) を求めてください。

- N ≤ 10

## 考え方

式の通りに、自分自身を呼ぶ関数（再帰）を書きます。`k = 0` で止まります。これは N の階乗です。

## 小さい例で確認

入力
```text
2
```

出力
```text
2
```

2 × 1 × 1 です。

## コード

```python
def f(k):
    if k == 0:
        return 1
    return k * f(k - 1)

print(f(int(input())))
```

計算量：O(N)

## 間違えやすいところ

- 止まる条件（k = 0）を忘れると、終わりません。

## 覚えておきたいこと

自分より小さい場合で決まるものは**再帰**で書ける。

# ABC234 A - Weird Function

[問題ページ](https://atcoder.jp/contests/abc234/tasks/abc234_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：関数を作る**

## 問題の要約

`f(x) = x² + 2x + 3` とします。`f(f(f(t) + t) + f(f(t)))` を求めてください。

## 考え方

関数 f を作り、式をそのまま書きます。

## 小さい例で確認

入力
```text
0
```

出力
```text
1371
```

f(0) = 3、f(3) = 18、f(18 + 18) = 1371 です。

## コード

```python
def f(x):
    return x * x + 2 * x + 3

t = int(input())
print(f(f(f(t) + t) + f(f(t))))
```

計算量：O(1)

## 間違えやすいところ

- かっこの対応に気をつけます。

## 覚えておきたいこと

同じ式を何回も使うなら**関数**。

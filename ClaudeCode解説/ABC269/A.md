# ABC269 A - Anyway Takahashi

[問題ページ](https://atcoder.jp/contests/abc269/tasks/abc269_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：計算と決まった文字**

## 問題の要約

`(a + b) × (c − d)` を 1 行目に、`Takahashi` を 2 行目に出力してください。

## 考え方

式の通りに計算し、`print` を 2 回使います。

## 小さい例で確認

入力
```text
1 2 5 3
```

出力
```text
6
Takahashi
```

3 × 2 です。

## コード

```python
a, b, c, d = map(int, input().split())
print((a + b) * (c - d))
print("Takahashi")
```

計算量：O(1)

## 間違えやすいところ

- かっこを忘れると、掛け算が先になります。

## 覚えておきたいこと

`print` 1 回で 1 行。

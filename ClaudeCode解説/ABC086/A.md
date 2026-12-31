# ABC086 A - Product

[問題ページ](https://atcoder.jp/contests/abc086/tasks/abc086_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：積の偶数・奇数**

## 問題の要約

a × b が奇数なら `Odd`、偶数なら `Even` を出力してください。

## 考え方

積を 2 で割った余りを調べます。両方が奇数のときだけ、積は奇数になります。

## 小さい例で確認

入力
```text
3 4
```

出力
```text
Even
```

12 は偶数です。

## コード

```python
a, b = map(int, input().split())
print("Odd" if a * b % 2 == 1 else "Even")
```

計算量：O(1)

## 間違えやすいところ

- 片方が奇数でも、もう片方が偶数なら積は偶数です。

## 覚えておきたいこと

偶数か奇数かは `% 2`。

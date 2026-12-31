# ABC334 A - Christmas Present

[問題ページ](https://atcoder.jp/contests/abc334/tasks/abc334_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい方の名前**

## 問題の要約

バットが B 円、グローブが G 円（違う値段）です。高い方を `Bat` か `Glove` で出力してください。

## 考え方

2 つをくらべます。

## 小さい例で確認

入力
```text
300 100
```

出力
```text
Bat
```

バットの方が高いです。

## コード

```python
B, G = map(int, input().split())
print("Bat" if B > G else "Glove")
```

計算量：O(1)

## 間違えやすいところ

- 入力の順番は、バットが先です。

## 覚えておきたいこと

2 つの比較は `if` 式。

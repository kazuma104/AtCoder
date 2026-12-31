# ABC059 B - Comparison

[問題ページ](https://atcoder.jp/contests/abc059/tasks/abc059_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：とても大きい整数の比較**

## 問題の要約

100 桁くらいまでの正の整数 A, B があります。`A > B` なら `GREATER`、`A < B` なら `LESS`、同じなら `EQUAL` を出力してください。

## 考え方

Python の整数には大きさの上限がないので、`int()` に直してそのままくらべられます。

ほかの言語では、文字列のまま、まず長さ（桁数）、同じなら辞書順でくらべます。

## 小さい例で確認

入力
```text
36
24
```

出力
```text
GREATER
```

36 は 24 より大きいです。

## コード

```python
A = int(input())
B = int(input())
if A > B:
    print("GREATER")
elif A < B:
    print("LESS")
else:
    print("EQUAL")
```

計算量：O(桁数)

## 間違えやすいところ

- 文字列のまま辞書順だけでくらべると、`9` が `10` より大きくなってしまいます。

## 覚えておきたいこと

Python は、**何桁の整数でも**扱える。

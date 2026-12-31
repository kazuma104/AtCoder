# ABC471 A - Nine or Nein

[問題ページ](https://atcoder.jp/contests/abc471/tasks/abc471_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：4つの計算を全部調べる**

## 問題の要約

`A + B`, `A − B`, `A × B`, `A ÷ B` のどれかが 9 なら `Nine`、どれも違えば `Nein` を出力してください。

## 考え方

割り算は、`A ÷ B = 9` を `A = 9B` に直して調べます。残りはそのままです。

## 小さい例で確認

入力
```text
18 2
```

出力
```text
Nine
```

18 ÷ 2 = 9 です。

## コード

```python
A, B = map(int, input().split())
print("Nine" if 9 in (A + B, A - B, A * B) or A == 9 * B else "Nein")
```

計算量：O(1)

## 間違えやすいところ

- `A // B` を使うと、19 ÷ 2 も 9 になってしまいます。

## 覚えておきたいこと

割り算の条件は、**掛け算に直す**。

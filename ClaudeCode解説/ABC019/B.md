# ABC019 B - 高橋くんと文字列圧縮

[問題ページ](https://atcoder.jp/contests/abc019/tasks/abc019_2) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ文字のかたまりに分ける**

## 問題の要約

文字列 s を、同じ文字が続く部分に分け、「文字と、続く個数」に変えてつなげてください（例：`aab` → `a2b1`）。

- |s| ≤ 1000

## 考え方

続いた同じ文字をまとめるには、`itertools.groupby` が便利です。`groupby(s)` は、「文字」と「続いているかたまり」を順に返します。

かたまりの長さは `len(list(g))` で数えます。

## 小さい例で確認

入力
```text
aabbbaad
```

出力
```text
a2b3a2d1
```

aa, bbb, aa, d に分かれます。

## コード

```python
from itertools import groupby

s = input()
ans = ""
for c, g in groupby(s):
    ans += c + str(len(list(g)))
print(ans)
```

計算量：O(|s|)

## 間違えやすいところ

- 文字ごとの合計の個数ではありません。離れた同じ文字は、別々に書きます。

## 覚えておきたいこと

続いた同じものをまとめる処理は、**ランレングス圧縮**といい、`groupby` で書ける。

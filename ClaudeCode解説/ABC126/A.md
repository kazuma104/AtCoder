# ABC126 A - Changing a Character

[問題ページ](https://atcoder.jp/contests/abc126/tasks/abc126_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1文字だけ小文字にする**

## 問題の要約

A, B, C でできた長さ N の文字列 S の、K 文字目だけを小文字にして出力してください。

## 考え方

前、K 文字目、後ろの 3 つに分け、真ん中だけ `lower()` で小文字にしてつなげます。K 文字目は `S[K-1]` です。

## 小さい例で確認

入力
```text
3 1
ABC
```

出力
```text
aBC
```

1 文字目が小文字になりました。

## コード

```python
N, K = map(int, input().split())
S = input()
print(S[:K - 1] + S[K - 1].lower() + S[K:])
```

計算量：O(1)

## 間違えやすいところ

- Python の文字列は、`S[0] = "a"` のように直接は書きかえられません。

## 覚えておきたいこと

1 文字の変更は、**前 + 新しい文字 + 後ろ**。

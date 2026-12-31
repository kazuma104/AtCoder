# ABC233 B - A Reverse

[問題ページ](https://atcoder.jp/contests/abc233/tasks/abc233_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中だけ逆にする**

## 問題の要約

文字列 S の、L 文字目から R 文字目までを逆の順にして出力してください。

## 考え方

前、真ん中、後ろに分け、真ん中だけ `[::-1]` で逆にします。

## 小さい例で確認

入力
```text
3 7
abcdefgh
```

出力
```text
abgfedch
```

cdefg が gfedc になります。

## コード

```python
L, R = map(int, input().split())
S = input()
print(S[:L - 1] + S[L - 1:R][::-1] + S[R:])
```

計算量：O(|S|)

## 間違えやすいところ

- `S[L-1:R]` が、L 文字目から R 文字目までです。

## 覚えておきたいこと

一部だけ変えるときは**分けてつなぐ**。

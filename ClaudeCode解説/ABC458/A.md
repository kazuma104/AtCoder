# ABC458 A - Chompers

[問題ページ](https://atcoder.jp/contests/abc458/tasks/abc458_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両はしから N 文字ずつ取る**

## 問題の要約

文字列 S の、先頭と最後から N 文字ずつ取り除いて出力してください。

## 考え方

`S[N:len(S) − N]` です。N は 1 以上なので `S[N:-N]` でもよいです。

## 小さい例で確認

入力
```text
abcdefg
2
```

出力
```text
cde
```

ab と fg を除きます。

## コード

```python
S = input()
N = int(input())
print(S[N:-N])
```

計算量：O(1)

## 間違えやすいところ

- N = 0 のときは `S[0:-0]` が空になります（この問題では出ません）。

## 覚えておきたいこと

後ろから数える場所は**マイナス**。

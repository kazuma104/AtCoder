# ABC479 B - Longest Rainy Streak

[問題ページ](https://atcoder.jp/contests/abc479/tasks/abc479_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：晴れで区切る**

## 問題の要約

晴れ `S` と雨 `R` の文字列で、雨が続いた日数の最大を求めてください（なければ 0）。

## 考え方

`S` で区切ると、雨の続きだけが残ります。その長さの最大が答えです。

## 小さい例で確認

入力
```text
7
RRSRRRS
```

出力
```text
3
```

2 日と 3 日です。

## コード

```python
N = int(input())
print(max(map(len, input().split("S"))))
```

計算量：O(N)

## 間違えやすいところ

- 雨がなくても、空の文字列が残るので 0 になります。

## 覚えておきたいこと

続きの長さは、**ほかの文字で `split`**。

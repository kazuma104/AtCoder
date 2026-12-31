# ABC158 A - Station and Bus

[問題ページ](https://atcoder.jp/contests/abc158/tasks/abc158_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両方の文字があるか**

## 問題の要約

A と B でできた 3 文字の文字列に、A と B の両方があるなら `Yes`、片方だけなら `No` を出力してください。

## 考え方

種類の数が 2 なら、両方があります。

## 小さい例で確認

入力
```text
ABA
```

出力
```text
Yes
```

A も B もあります。

## コード

```python
print("Yes" if len(set(input())) == 2 else "No")
```

計算量：O(1)

## 間違えやすいところ

- となり同士だけでなく、どの 2 駅の組でもかまいません。

## 覚えておきたいこと

種類の数は `len(set(…))`。

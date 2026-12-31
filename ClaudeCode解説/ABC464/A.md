# ABC464 A - Decisive Battle

[問題ページ](https://atcoder.jp/contests/abc464/tasks/abc464_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数をくらべる**

## 問題の要約

E と W の文字列で、E が多ければ `East`、W が多ければ `West` を出力してください（同じ数にはならない）。

## 考え方

それぞれ数えてくらべます。

## 小さい例で確認

入力
```text
EWE
```

出力
```text
East
```

E が 2 個です。

## コード

```python
S = input()
print("East" if S.count("E") > S.count("W") else "West")
```

計算量：O(|S|)

## 間違えやすいところ

- 長さが奇数なので、引き分けはありません。

## 覚えておきたいこと

多い方は `count` でくらべる。

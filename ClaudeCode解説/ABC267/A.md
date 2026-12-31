# ABC267 A - Saturday

[問題ページ](https://atcoder.jp/contests/abc267/tasks/abc267_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：表で数える**

## 問題の要約

平日の曜日（英語）が与えられます。次の土曜日まで何日か求めてください。

## 考え方

リストに月曜から順に入れると、月曜が 5 日、火曜が 4 日、… です。`5 − 番号` で求まります。

## 小さい例で確認

入力
```text
Wednesday
```

出力
```text
3
```

木、金、土です。

## コード

```python
W = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
print(5 - W.index(input()))
```

計算量：O(1)

## 間違えやすいところ

- 番号は 0 から始まります。

## 覚えておきたいこと

順番のあるものは**リストの番号**で計算する。

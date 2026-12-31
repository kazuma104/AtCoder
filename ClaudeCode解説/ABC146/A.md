# ABC146 A - Can't Wait for Holiday

[問題ページ](https://atcoder.jp/contests/abc146/tasks/abc146_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：表の場所から計算する**

## 問題の要約

今日の曜日（SUN, MON, …, SAT）が与えられます。次の日曜日（明日以降）は何日後か求めてください。

## 考え方

SUN を 0、MON を 1、… SAT を 6 とすると、次の日曜日は `7 − 番号` 日後です。番号は、リストの `index` で求めます。

## 小さい例で確認

入力
```text
SAT
```

出力
```text
1
```

土曜日の次の日です。

## コード

```python
W = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]
print(7 - W.index(input()))
```

計算量：O(1)

## 間違えやすいところ

- 今日が日曜日のときは、0 ではなく 7 です。

## 覚えておきたいこと

順番のあるものは、**番号に直して**計算する。

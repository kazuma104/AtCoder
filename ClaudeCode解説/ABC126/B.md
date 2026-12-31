# ABC126 B - YYMM or MMYY

[問題ページ](https://atcoder.jp/contests/abc126/tasks/abc126_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：月になれるのは 01〜12**

## 問題の要約

4 桁の数字列が、「年の下 2 桁 + 月」（YYMM）か「月 + 年の下 2 桁」（MMYY）かを調べます。片方だけなら `YYMM` か `MMYY`、両方あり得るなら `AMBIGUOUS`、どちらでもないなら `NA` を出力してください。

## 考え方

年の 2 桁は何でもよいので、条件は「月の部分が 1 以上 12 以下か」だけです。

- 後ろ 2 桁が月になれる → YYMM があり得る
- 前 2 桁が月になれる → MMYY があり得る

## 小さい例で確認

入力
```text
1905
```

出力
```text
YYMM
```

19 は月になれず、05 は月になれます。

## コード

```python
S = input()
mmyy = 1 <= int(S[:2]) <= 12
yymm = 1 <= int(S[2:]) <= 12
if yymm and mmyy:
    print("AMBIGUOUS")
elif yymm:
    print("YYMM")
elif mmyy:
    print("MMYY")
else:
    print("NA")
```

計算量：O(1)

## 間違えやすいところ

- `00` は月になれません。

## 覚えておきたいこと

2 つの条件を変数に入れると、**4 通りの場合分け**が書きやすい。

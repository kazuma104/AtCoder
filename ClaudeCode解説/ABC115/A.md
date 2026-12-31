# ABC115 A - Christmas Eve Eve Eve

[問題ページ](https://atcoder.jp/contests/abc115/tasks/abc115_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：言葉をくり返す**

## 問題の要約

D 日（22〜25）について、25 なら `Christmas`、24 なら `Christmas Eve`、23 なら `Christmas Eve Eve`、22 なら `Christmas Eve Eve Eve` を出力してください。

## 考え方

` Eve` は、25 日から離れた日数だけつきます。`" Eve" * (25 − D)` で、必要な回数だけくり返せます。

## 小さい例で確認

入力
```text
23
```

出力
```text
Christmas Eve Eve
```

2 日前なので、Eve が 2 回です。

## コード

```python
D = int(input())
print("Christmas" + " Eve" * (25 - D))
```

計算量：O(1)

## 間違えやすいところ

- Eve の前の空白を、くり返す部分に入れておきます。

## 覚えておきたいこと

文字列のくり返しは `文字列 * 回数`。

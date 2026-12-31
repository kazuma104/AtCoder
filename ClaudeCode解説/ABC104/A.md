# ABC104 A - Rated for Me

[問題ページ](https://atcoder.jp/contests/abc104/tasks/abc104_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい方から分ける**

## 問題の要約

レートが 1200 未満なら `ABC`、2800 未満なら `ARC`、それ以外は `AGC` を出力してください。

## 考え方

小さい方から順に調べます。最初に当てはまったものが答えです。

## 小さい例で確認

入力
```text
1199
```

出力
```text
ABC
```

1200 未満です。

## コード

```python
R = int(input())
if R < 1200:
    print("ABC")
elif R < 2800:
    print("ARC")
else:
    print("AGC")
```

計算量：O(1)

## 間違えやすいところ

- ちょうど 1200 は `ARC`、ちょうど 2800 は `AGC` です。

## 覚えておきたいこと

範囲の場合分けは `elif` で順に。

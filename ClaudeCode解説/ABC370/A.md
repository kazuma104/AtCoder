# ABC370 A - Raise Both Hands

[問題ページ](https://atcoder.jp/contests/abc370/tasks/abc370_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：片方だけか**

## 問題の要約

左手 L と右手 R（上げていれば 1）があります。左だけなら `Yes`、右だけなら `No`、両方か、どちらも上げていなければ `Invalid` を出力してください。

## 考え方

L と R が同じなら `Invalid`、違えば L が 1 かどうかで分けます。

## 小さい例で確認

入力
```text
1 0
```

出力
```text
Yes
```

左だけです。

## コード

```python
L, R = map(int, input().split())
if L == R:
    print("Invalid")
elif L == 1:
    print("Yes")
else:
    print("No")
```

計算量：O(1)

## 間違えやすいところ

- 0 0 と 1 1 の両方が `Invalid` です。

## 覚えておきたいこと

「片方だけ」は `L != R`。

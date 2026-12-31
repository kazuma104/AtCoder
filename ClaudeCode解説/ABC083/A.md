# ABC083 A - Libra

[問題ページ](https://atcoder.jp/contests/abc083/tasks/abc083_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左右の重さをくらべる**

## 問題の要約

左の皿に A と B、右の皿に C と D のおもりを乗せます。左に傾くなら `Left`、つり合うなら `Balanced`、右に傾くなら `Right` を出力してください。

## 考え方

左右の合計を計算して、大小で分けます。

## 小さい例で確認

入力
```text
3 8 7 1
```

出力
```text
Left
```

11 と 8 です。

## コード

```python
A, B, C, D = map(int, input().split())
left = A + B
right = C + D
if left > right:
    print("Left")
elif left == right:
    print("Balanced")
else:
    print("Right")
```

計算量：O(1)

## 間違えやすいところ

- つり合う場合を忘れないようにします。

## 覚えておきたいこと

大小の比較は、**大きい・等しい・小さいの 3 通り**。

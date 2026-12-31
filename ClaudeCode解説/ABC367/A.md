# ABC367 A - Shout Everyday

[問題ページ](https://atcoder.jp/contests/abc367/tasks/abc367_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1時間ずつ調べる**

## 問題の要約

毎日 B 時に寝て、C 時に起きます。A 時に起きているなら `Yes`、寝ているなら `No` を出力してください（A, B, C は全部違う）。

## 考え方

B 時から C 時まで、1 時間ずつ進めて、途中で A 時になるかを調べます。24 時は 0 時にもどすので、日付をまたぐ場合も同じように書けます。

## 小さい例で確認

入力
```text
21 8 14
```

出力
```text
Yes
```

寝ているのは 8 時〜14 時です。

## コード

```python
A, B, C = map(int, input().split())
awake = True
t = B
while t != C:
    if t == A:
        awake = False
    t = (t + 1) % 24
print("Yes" if awake else "No")
```

計算量：O(1)

## 間違えやすいところ

- 22 時に寝て 7 時に起きる、のようにまたぐ場合があります。

## 覚えておきたいこと

時刻が輪になるときは、**余りで 1 つずつ進める**。

# ABC154 A - Remaining Balls

[問題ページ](https://atcoder.jp/contests/abc154/tasks/abc154_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ方を1減らす**

## 問題の要約

S と書かれたボールが A 個、T と書かれたボールが B 個あります。U と書かれたボールを 1 個捨てました。それぞれの残りを出力してください。

## 考え方

U が S と同じなら A を、違えば B を 1 減らします。

## 小さい例で確認

入力
```text
red blue
3 4
red
```

出力
```text
2 4
```

red を 1 個捨てました。

## コード

```python
S, T = input().split()
A, B = map(int, input().split())
U = input()
if U == S:
    A -= 1
else:
    B -= 1
print(A, B)
```

計算量：O(1)

## 間違えやすいところ

- S と T は必ず違うので、両方が減ることはありません。

## 覚えておきたいこと

`A -= 1` は `A = A - 1` と同じ。

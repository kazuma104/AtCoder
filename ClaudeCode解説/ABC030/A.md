# ABC030 A - 勝率計算

[問題ページ](https://atcoder.jp/contests/abc030/tasks/abc030_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：分数をかけ算でくらべる**

## 問題の要約

高橋は A 試合で B 勝、青木は C 試合で D 勝です。勝率が高い方（`TAKAHASHI` か `AOKI`）を、同じなら `DRAW` を出力してください。

## 考え方

勝率は `B/A` と `D/C` です。小数で計算すると、同じはずの値が少しずれることがあります。

両方に `A × C` を掛けると、**整数だけで**くらべられます。

```
B/A と D/C の大小 ＝ B×C と D×A の大小
```

## 小さい例で確認

入力
```text
5 2 6 3
```

出力
```text
AOKI
```

2 × 6 = 12 と 3 × 5 = 15 をくらべます。

## コード

```python
A, B, C, D = map(int, input().split())
x = B * C
y = D * A
if x > y:
    print("TAKAHASHI")
elif x < y:
    print("AOKI")
else:
    print("DRAW")
```

計算量：O(1)

## 間違えやすいところ

- 割り算の小数のまま `==` でくらべるのは危険です。

## 覚えておきたいこと

分数の大小は、**かけ算に直して整数で**くらべる。

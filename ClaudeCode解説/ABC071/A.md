# ABC071 A - Meal Delivery

[問題ページ](https://atcoder.jp/contests/abc071/tasks/abc071_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：距離をくらべる**

## 問題の要約

数直線の x に住んでいて、店 A は a、店 B は b にあります。近い方の店（`A` か `B`）を出力してください。

## 考え方

距離は差の絶対値 `abs(x − a)` です。2 つをくらべます。

## 小さい例で確認

入力
```text
5 2 7
```

出力
```text
B
```

距離は 3 と 2 です。

## コード

```python
x, a, b = map(int, input().split())
print("A" if abs(x - a) < abs(x - b) else "B")
```

計算量：O(1)

## 間違えやすいところ

- 店は、左右どちらにもあり得るので、`abs` が必要です。

## 覚えておきたいこと

数直線の距離は、**差の絶対値**。

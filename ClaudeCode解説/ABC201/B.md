# ABC201 B - Do you know the second highest mountain?

[問題ページ](https://atcoder.jp/contests/abc201/tasks/abc201_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：高さで並べて2番目**

## 問題の要約

N 個の山の名前と高さ（全部違う）があります。2 番目に高い山の名前を求めてください。

## 考え方

`(高さ, 名前)` の組にして並べ替えます。組は 1 つ目の高さでくらべられるので、後ろから 2 番目の名前が答えです。

## 小さい例で確認

入力
```text
3
Everest 8849
K2 8611
Kangchenjunga 8586
```

出力
```text
K2
```

8611 が 2 番目です。

## コード

```python
N = int(input())
M = []
for _ in range(N):
    S, T = input().split()
    M.append((int(T), S))
M.sort()
print(M[-2][1])
```

計算量：O(N log N)

## 間違えやすいところ

- 高さを文字列のままにすると、辞書順で並んでしまいます。

## 覚えておきたいこと

何かの順に並べるときは、**基準を先頭にした組**を作る。

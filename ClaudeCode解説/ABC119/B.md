# ABC119 B - Digital Gifts

[問題ページ](https://atcoder.jp/contests/abc119/tasks/abc119_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：単位で分けて足す**

## 問題の要約

N 人からのお年玉が、`数 JPY`（円）か `数 BTC`（1 BTC = 380000 円）で与えられます。合計は何円か求めてください。

## 考え方

1 行ずつ読み、JPY ならそのまま、BTC なら 380000 倍して足します。数は小数のこともあるので、`float` で読みます。

## 小さい例で確認

入力
```text
2
10000 JPY
0.10000000 BTC
```

出力
```text
48000.0
```

10000 + 38000 = 48000 です。

## コード

```python
N = int(input())
total = 0
for _ in range(N):
    x, u = input().split()
    if u == "JPY":
        total += float(x)
    else:
        total += float(x) * 380000
print(total)
```

計算量：O(N)

## 間違えやすいところ

- `int("0.1")` はエラーになります。

## 覚えておきたいこと

小数の入力は `float()`。

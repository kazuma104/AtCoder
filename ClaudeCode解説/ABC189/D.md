# ABC189 D - Logical Expression

[問題ページ](https://atcoder.jp/contests/abc189/tasks/abc189_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：TrueとFalseの個数**

## 問題の要約

変数 x_0〜x_N を、AND と OR で左から順に計算します。最後の結果が True になる変数の決め方は何通りですか。

- N ≤ 60

## 考え方

変数の決め方は最大 `2^61` 通りですが、大事なのは「今の結果が True か False か」だけです。それぞれになる決め方の数を数えます。

次の変数は True と False の2通りです。

- **AND**：True になるのは「今が True」で「次も True」のときだけ → `t`
- **OR**：今が True なら次は何でもよく（`2t`）、今が False なら次が True（`f`） → `2t + f`

False の数は、全体（`2(t + f)`）から True の数を引けば求まります。

## 小さい例で確認

入力
```text
2
AND
OR
```

出力
```text
5
```

AND の後 t = 1, f = 3。OR の後 2×1 + 3 = 5 です。

## コード

```python
N = int(input())
t = f = 1  # x_0 だけのとき
for _ in range(N):
    total = 2 * (t + f)
    if input() == "OR":
        t = 2 * t + f
    f = total - t
print(t)
```

計算量：O(N)

## 間違えやすいところ

- 普通の式と違って、AND を先に計算するのではなく、左から順に計算します。

## 覚えておきたいこと

全部の決め方の代わりに、**結果ごとの個数**だけを持つ。

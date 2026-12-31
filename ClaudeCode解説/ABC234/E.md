# ABC234 E - Arithmetic Number

[問題ページ](https://atcoder.jp/contests/abc234/tasks/abc234_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：等差数を全部作る**

## 問題の要約

桁の数字が等差数列になっている数を「等差数」といいます（1桁も含む）。X 以上で最小の等差数を求めてください。

- X ≤ 10^17

## 考え方

等差数は、「最初の数字（1〜9）」「差（−9〜9）」「桁数」で決まります。桁数を18桁までとしても、`9 × 19 × 18` = 約3000個しかありません。

全部作って、X 以上のものの最小を探します。

途中で数字が 0〜9 からはみ出したら、そこで終わります。

## 小さい例で確認

入力
```text
152
```

出力
```text
159
```

1, 5, 9 で差が4です。

## コード

```python
X = int(input())
best = 10**20
for first in range(1, 10):
    for diff in range(-9, 10):
        number = 0
        digit = first
        for _ in range(18):
            number = number * 10 + digit
            if number >= X:
                best = min(best, number)
            digit += diff
            if not 0 <= digit <= 9:
                break
print(best)
```

計算量：O(9 × 19 × 18)

## 間違えやすいところ

- X = 10^17 は18桁なので、18桁の数まで作る必要があります（111…1 がある）。

## 覚えておきたいこと

条件を満たすものが少ないなら、**全部作って**探す。

# ABC444 D - Many Repunit Sum

[問題ページ](https://atcoder.jp/contests/abc444/tasks/abc444_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁ごとに 1 の個数を数えて、繰り上がり**

## 問題の要約

1 を A_i 個つなげた数（111…1）を、i = 1〜N について全部足した値を求めてください。

- N, A_i ≤ 2×10^5

## 考え方

足す数は最大 20 万桁なので、そのまま足すと遅いです。

筆算のように、**桁ごと**に考えます。下から j 桁目（0 から数える）に 1 があるのは、`A_i > j` の数だけです。だから、桁ごとの合計は「A_i が j より大きいものの個数」です。

個数は、A の大きい方から数えていけば、全部の桁で求まります。あとは、下の桁から順に、繰り上がりを計算します。

## 小さい例で確認

入力
```text
3
1 3 3
```

出力
```text
223
```

1 + 111 + 111 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
top = max(A)
count = [0] * (top + 1)
for a in A:
    count[a - 1] += 1
for j in range(top - 1, -1, -1):  # count[j] = A が j より大きいものの個数
    count[j] += count[j + 1]
digits = []
carry = 0
for j in range(top):
    carry += count[j]
    digits.append(str(carry % 10))
    carry //= 10
if carry:
    digits.append(str(carry)[::-1])
print("".join(reversed(digits)))
```

計算量：O(N + 最大の A)

## 間違えやすいところ

- 最後の繰り上がりが2桁以上になることもあります。

## 覚えておきたいこと

とても大きい数の足し算は、**桁ごとの合計 + 繰り上がり**。

# ABC233 E - Σ[k=0..10^100]floor(X／10^k)

[問題ページ](https://atcoder.jp/contests/abc233/tasks/abc233_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁ごとに足して繰り上げる**

## 問題の要約

X を 10^k で割った商（切り捨て）を、k = 0, 1, 2, … について全部足してください。

- X < 10^500000

## 考え方

X = 1234 なら、`1234 + 123 + 12 + 1` です。筆算のように縦に並べると、

- 1の位：4 + 3 + 2 + 1 = X の**全部の桁の合計**
- 10の位：3 + 2 + 1 = 一番下を除いた桁の合計
- 100の位：2 + 1

となります。だから、上の桁からの**累積和**を求めれば、それぞれの位の合計が分かります。

下の位から順に繰り上げていけば、答えになります。

## 小さい例で確認

入力
```text
1234
```

出力
```text
1370
```

1の位が 10、10の位が 6、100の位が 3、1000の位が 1 です。

## コード

```python
from itertools import accumulate

X = input()
sums = list(accumulate(map(int, X)))  # 上の桁からの合計
result = []
carry = 0
for s in reversed(sums):
    carry += s
    result.append(str(carry % 10))
    carry //= 10
while carry:
    result.append(str(carry % 10))
    carry //= 10
print("".join(reversed(result)))
```

計算量：O(桁数)

## 間違えやすいところ

- 50万桁の数を整数のまま何度も割ると、時間がかかりすぎます。

## 覚えておきたいこと

とても長い数の計算は、**桁ごとに合計して、最後に繰り上げる**。

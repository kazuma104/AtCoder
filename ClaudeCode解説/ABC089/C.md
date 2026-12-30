# ABC089 C - March

[問題ページ](https://atcoder.jp/contests/abc089/tasks/abc089_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：種類ごとに数えて組み合わせ**

## 問題の要約

N 人から、名前の最初の文字が M, A, R, C, H のどれかで、全員違う文字になるように3人選びます。何通りありますか。

- N ≤ 10^5

## 考え方

人を1人ずつ選ぶと多すぎますが、**文字は5種類だけ**です。

文字ごとの人数を数えておき、5種類から3種類を選ぶ `C(5,3) = 10` 通りを全部試します。それぞれの人数を掛けると、その3文字での選び方の数になります。

## 小さい例で確認

入力
```text
5
MASHIKE
RUMOI
OBIRA
HABORO
HOROKANAI
```

出力
```text
2
```

M が1人、R が1人、H が2人。M・R・H の選び方が 1×1×2 = 2 通りです。

## コード

```python
from itertools import combinations

N = int(input())
count = {c: 0 for c in "MARCH"}
for _ in range(N):
    first = input()[0]
    if first in count:
        count[first] += 1

print(sum(count[a] * count[b] * count[c] for a, b, c in combinations("MARCH", 3)))
```

計算量：O(N)

## 間違えやすいところ

- 人数が 0 の文字が入っていれば、掛け算の結果も 0 になるので、特別な処理はいりません。

## 覚えておきたいこと

人数が多くても種類が少ないときは、**種類で組み合わせ**を考える。

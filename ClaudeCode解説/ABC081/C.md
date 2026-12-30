# ABC081 C - Not so Diverse

[問題ページ](https://atcoder.jp/contests/abc081/tasks/arc086_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数の少ないものから**

## 問題の要約

N 個のボールに整数が書かれています。書き換えて、整数の種類を K 種類以下にします。書き換える最小の個数を求めてください。

- N ≤ 2×10^5

## 考え方

整数ごとに、ボールの個数を数えます。残す K 種類は、**個数の多いもの**を選ぶのが最善です。

残さない種類のボールは、全部書き換えなければいけません。だから、個数の多い順に並べて、K 番目より後ろの個数を合計すれば答えです。

## 小さい例で確認

入力
```text
6 2
1 1 1 2 2 3
```

出力
```text
1
```

1 が3個、2 が2個、3 が1個。多い方から2種類残し、3 の1個を書き換えます。

## コード

```python
from collections import Counter

N, K = map(int, input().split())
count = Counter(input().split())
numbers = sorted(count.values(), reverse=True)
print(sum(numbers[K:]))
```

計算量：O(N log N)

## 間違えやすいところ

- 種類が最初から K 以下のときは、`numbers[K:]` が空なので、自動的に 0 になります。

## 覚えておきたいこと

「種類を減らす」ときは、**個数の少ない種類**から消す。

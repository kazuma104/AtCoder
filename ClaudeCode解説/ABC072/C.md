# ABC072 C - Together

[問題ページ](https://atcoder.jp/contests/abc072/tasks/arc082_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：影響する先に加える**

## 問題の要約

N 個の整数に、それぞれ「+1」「−1」「何もしない」のどれかを1回行います。同じ値になる個数の最大値を求めてください。

- N ≤ 10^5

## 考え方

数 a は、`a−1, a, a+1` のどれにでもなれます。そこで、a を見るたびに、この3つの値の個数を1ずつ増やします。

値 X の個数は「X になれる数の個数」です。その最大値が答えです。

## 小さい例で確認

入力
```text
5
1 2 4 3 9
```

出力
```text
3
```

X = 3 には、2, 3, 4 の3つがなれます。

## コード

```python
from collections import Counter

N = int(input())
count = Counter()
for a in map(int, input().split()):
    for x in (a - 1, a, a + 1):
        count[x] += 1
print(max(count.values()))
```

計算量：O(N)

## 間違えやすいところ

- 配列を使う場合、a = 0 のとき a−1 が −1 になるので、位置に注意します。`Counter` なら気にしなくて大丈夫です。

## 覚えておきたいこと

「なれる値」の**全部に1票ずつ**入れて、最大を探す。

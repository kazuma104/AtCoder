# ABC206 C - Swappable

[問題ページ](https://atcoder.jp/contests/abc206/tasks/abc206_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全体から同じものを引く**

## 問題の要約

N 個の数から2つ選びます。値が違う組は何通りありますか。

- N ≤ 3×10^5

## 考え方

値が違う組を直接数えるより、「**全部の組 − 値が同じ組**」の方が簡単です。

- 全部：`N × (N − 1) ÷ 2`
- 同じ：値ごとに個数 c を数え、`c × (c − 1) ÷ 2` を足す

## 小さい例で確認

入力
```text
3
1 7 1
```

出力
```text
2
```

3通りから、(1, 1) の1通りを引きます。

## コード

```python
from collections import Counter

N = int(input())
count = Counter(input().split())
same = sum(c * (c - 1) // 2 for c in count.values())
print(N * (N - 1) // 2 - same)
```

計算量：O(N)

## 間違えやすいところ

- 2重ループだと、約450億回になります。

## 覚えておきたいこと

「違う」ものは、**全体 − 同じ**で数える。

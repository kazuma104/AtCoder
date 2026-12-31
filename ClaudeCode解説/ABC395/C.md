# ABC395 C - Shortest Duplicate Subarray

[問題ページ](https://atcoder.jp/contests/abc395/tasks/abc395_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ値の、直前との間隔の最小**

## 問題の要約

数列 A の連続する部分で、同じ値を2個以上含むもののうち、一番短いものの長さを求めてください（なければ −1）。

- N ≤ 2×10^5

## 考え方

一番短いものは、両はしが同じ値で、途中に同じ値がない形です。だから、同じ値が**直前に出た場所**との間隔だけを調べればよいです。

「値 → 最後に出た場所」を辞書で持ち、`i − （直前の場所） + 1` の最小を求めます。

## 小さい例で確認

入力
```text
5
3 2 3 4 2
```

出力
```text
3
```

3 2 3 です。

## コード

```python
N = int(input())
last = {}
best = N + 1
for i, a in enumerate(map(int, input().split())):
    if a in last:
        best = min(best, i - last[a] + 1)
    last[a] = i
print(best if best <= N else -1)
```

計算量：O(N)

## 間違えやすいところ

- 長さは、場所の差に 1 を足したものです。

## 覚えておきたいこと

「同じ値が2回」の一番短い部分は、**直前の同じ値**だけを見る。

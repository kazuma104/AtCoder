# ABC252 F - Bread

[問題ページ](https://atcoder.jp/contests/abc252/tasks/abc252_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆から見て、短いものからくっつける**

## 問題の要約

長さ L のパンを切り分けて、N 人に長さ A_i のパンを1つずつ配ります。長さ k のパンを2つに切ると、コストが k かかります。最小のコストを求めてください（余りがあってもよい）。

- N ≤ 2×10^5

## 考え方

切る操作を**逆**から見ると、「2つのパンをくっつけて、くっつけた長さだけコストがかかる」となります。

最後に長さ L の1つにすればよいので、余り `L − ΣA` も1つのパンと考えて（0 なら考えない）、N+1 個のパンを1つにくっつけます。

このコストを最小にするには、いつも**一番短い2つ**をくっつければよいことが知られています（**ハフマン符号**と同じ考え方）。短いパンほど、何度もコストに数えられるようにするのが得だからです。

一番短い2つは、ヒープで取り出します。

## 小さい例で確認

入力
```text
2 6
1 2
```

出力
```text
9
```

1 と 2 で 3、余りの 3 と合わせて 6、合計 9 です。

## コード

```python
from heapq import heapify, heappush, heappop

N, L = map(int, input().split())
breads = list(map(int, input().split()))
rest = L - sum(breads)
if rest > 0:
    breads.append(rest)
heapify(breads)
cost = 0
while len(breads) > 1:
    x = heappop(breads) + heappop(breads)
    cost += x
    heappush(breads, x)
print(cost)
```

計算量：O(N log N)

## 間違えやすいところ

- 余りが 0 のときに、長さ 0 のパンを加えてはいけません（むだな1回が増える）。

## 覚えておきたいこと

切り分けの最小コストは、**逆にくっつけて、短い2つから**（ハフマン）。

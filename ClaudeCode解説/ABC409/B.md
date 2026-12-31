# ABC409 B - Citation

[問題ページ](https://atcoder.jp/contests/abc409/tasks/abc409_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：x を全部試す**

## 問題の要約

列 A に x 以上の数が x 個以上ある、最大の x（0 以上）を求めてください。

- N ≤ 100

## 考え方

x は、個数の条件から N 以下です。0 から N まで全部試し、条件を満たす最大のものを答えます。

## 小さい例で確認

入力
```text
3
1 2 1
```

出力
```text
1
```

2 以上は 1 個だけなので、x = 2 はだめです。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print(max(x for x in range(N + 1) if sum(a >= x for a in A) >= x))
```

計算量：O(N²)

## 間違えやすいところ

- 答えは A の中の数とは限りません。

## 覚えておきたいこと

答えの範囲が狭ければ、**全部試して条件を調べる**。

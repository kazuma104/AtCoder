# ABC444 B - Digit Sum

[問題ページ](https://atcoder.jp/contests/abc444/tasks/abc444_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の数で桁の和を求める**

## 問題の要約

N 以下の正の整数のうち、桁の和が K のものの個数を求めてください。

- N ≤ 10^5

## 考え方

1 から N まで全部調べます。1 つの数は多くても 6 桁なので、60 万回ほどの計算です。

## 小さい例で確認

入力
```text
30 3
```

出力
```text
4
```

3, 12, 21, 30 です。

## コード

```python
N, K = map(int, input().split())
print(sum(sum(map(int, str(n))) == K for n in range(1, N + 1)))
```

計算量：O(N log N)

## 間違えやすいところ

- K がとても大きいときは、自然に 0 個になります。

## 覚えておきたいこと

桁の和は `sum(map(int, str(n)))`。

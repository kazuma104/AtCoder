# ABC388 B - Heavy Snake

[問題ページ](https://atcoder.jp/contests/abc388/tasks/abc388_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：日ごとに最大を求める**

## 問題の要約

N 匹のヘビの太さ T_i と長さ L_i があります。k = 1, 2, …, D について、全部の長さが k 伸びたときの、重さ（太さ × 長さ）の最大を求めてください。

- N, D ≤ 100

## 考え方

k ごとに、`T × (L + k)` の最大を計算します。1 万回で済みます。

## 小さい例で確認

入力
```text
4 3
3 3
5 1
2 4
1 10
```

出力
```text
12
15
20
```

k = 3 のとき、2 匹目が 5 × 4 = 20 です。

## コード

```python
N, D = map(int, input().split())
S = [tuple(map(int, input().split())) for _ in range(N)]
for k in range(1, D + 1):
    print(max(t * (l + k) for t, l in S))
```

計算量：O(ND)

## 間違えやすいところ

- 最初に一番重いヘビが、ずっと一番とは限りません。

## 覚えておきたいこと

回数が少なければ、**毎回計算し直す**。

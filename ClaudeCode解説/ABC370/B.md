# ABC370 B - Binary Alchemy

[問題ページ](https://atcoder.jp/contests/abc370/tasks/abc370_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい方を行にする**

## 問題の要約

元素 i と j を合成すると、i ≥ j なら `A[i][j]`、i < j なら `A[j][i]` になります。元素 1 に、元素 1, 2, …, N を順に合成した結果を求めてください。

- N ≤ 100

## 考え方

今の元素を x として、`x = A[大きい方][小さい方]` を N 回くり返します。

## 小さい例で確認

入力
```text
4
3
2 4
3 1 2
2 1 2 4
```

出力
```text
2
```

1 → 3 → 1 → 3 → 2 です。

## コード

```python
N = int(input())
A = [[0] * (N + 1)]
for _ in range(N):
    A.append([0] + list(map(int, input().split())))
x = 1
for j in range(1, N + 1):
    x = A[max(x, j)][min(x, j)]
print(x)
```

計算量：O(N²)

## 間違えやすいところ

- 三角形の表なので、行と列を逆にすると範囲の外になります。

## 覚えておきたいこと

半分だけの表は、**大きい方・小さい方で引く**。

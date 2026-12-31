# ABC102 B - Maximum Difference

[問題ページ](https://atcoder.jp/contests/abc102/tasks/abc102_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最大と最小の差**

## 問題の要約

N 個の整数から 2 つ選んだときの、差の絶対値の最大を求めてください。

## 考え方

差が一番大きくなるのは、**最大と最小**を選んだときです。

## 小さい例で確認

入力
```text
4
1 4 6 3
```

出力
```text
5
```

6 − 1 = 5 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print(max(A) - min(A))
```

計算量：O(N)

## 間違えやすいところ

- 全部の組を調べなくても求まります。

## 覚えておきたいこと

差の最大は **最大 − 最小**。

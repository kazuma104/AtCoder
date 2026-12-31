# ABC330 B - Minimize Abs 1

[問題ページ](https://atcoder.jp/contests/abc330/tasks/abc330_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：範囲の中におさめる**

## 問題の要約

整数 A_i ごとに、L 以上 R 以下の整数の中で、A_i に一番近いものを求めてください。

- N ≤ 2 × 10^5

## 考え方

- A_i が L より小さい：L
- A_i が R より大きい：R
- 範囲の中：A_i 自身

これは `min(max(A, L), R)` とまとめて書けます。

## 小さい例で確認

入力
```text
5 4 7
3 1 4 9 7
```

出力
```text
4 4 4 7 7
```

3 と 1 は 4 に、9 は 7 になります。

## コード

```python
N, L, R = map(int, input().split())
print(*[min(max(a, L), R) for a in map(int, input().split())])
```

計算量：O(N)

## 間違えやすいところ

- `min` と `max` を逆にすると、いつも同じ値になってしまいます。

## 覚えておきたいこと

範囲におさめるのは `min(max(x, L), R)`。

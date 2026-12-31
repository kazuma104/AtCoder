# ABC280 B - Inverse Prefix Sum

[問題ページ](https://atcoder.jp/contests/abc280/tasks/abc280_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：となりとの差を取る**

## 問題の要約

列 S は、列 A の先頭からの合計（累積和）です。もとの A を求めてください。

## 考え方

`S_k = S_(k−1) + A_k` なので、`A_k = S_k − S_(k−1)` です。S の前に 0 をつけておくと、1 番目も同じ式で求まります。

## 小さい例で確認

入力
```text
3
3 4 8
```

出力
```text
3 1 4
```

3, 4 − 3, 8 − 4 です。

## コード

```python
N = int(input())
S = [0] + list(map(int, input().split()))
print(*[S[i + 1] - S[i] for i in range(N)])
```

計算量：O(N)

## 間違えやすいところ

- 1 番目はそのままの値です。

## 覚えておきたいこと

累積和の逆は**となりとの差**。

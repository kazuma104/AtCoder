# ABC203 B - AtCoder Condominium

[問題ページ](https://atcoder.jp/contests/abc203/tasks/abc203_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部屋番号を全部足す**

## 問題の要約

N 階建て、各階 K 室のマンションで、i 階の j 号室の番号は `i0j` です。全部の部屋番号の合計を求めてください。

## 考え方

`i0j` は `100i + j` です。部屋は多くても 81 室なので、2 重の繰り返しで全部足します。

## 小さい例で確認

入力
```text
1 2
```

出力
```text
203
```

101 + 102 です。

## コード

```python
N, K = map(int, input().split())
print(sum(100 * i + j for i in range(1, N + 1) for j in range(1, K + 1)))
```

計算量：O(NK)

## 間違えやすいところ

- 階も部屋も、1 から始まります。

## 覚えておきたいこと

番号は、**桁の重みで式にする**。

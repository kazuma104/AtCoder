# ABC163 A - Circle Pond

[問題ページ](https://atcoder.jp/contests/abc163/tasks/abc163_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：円周の式**

## 問題の要約

半径 R の円の周の長さを求めてください。

## 考え方

円周は `2 × 円周率 × R` です。円周率は `math.pi` を使います。

## 小さい例で確認

入力
```text
1
```

出力
```text
6.28318530718
```

2 × 3.14159… です。

## コード

```python
from math import pi

R = int(input())
print(2 * pi * R)
```

計算量：O(1)

## 間違えやすいところ

- 面積（円周率 × R × R）と間違えないようにします。

## 覚えておきたいこと

円周率は `math.pi`。

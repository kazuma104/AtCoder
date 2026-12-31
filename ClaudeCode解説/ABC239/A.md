# ABC239 A - Horizon

[問題ページ](https://atcoder.jp/contests/abc239/tasks/abc239_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平方根の計算**

## 問題の要約

`√(x (12800000 + x))` に x = H を入れた値を求めてください。

## 考え方

式の通りに計算します。`math.sqrt` を使います。

## 小さい例で確認

入力
```text
333
```

出力
```text
65287.907678222
```

√(333 × 12800333) です。

## コード

```python
from math import sqrt

H = int(input())
print(sqrt(H * (12800000 + H)))
```

計算量：O(1)

## 間違えやすいところ

- かっこを忘れないようにします。

## 覚えておきたいこと

平方根は `math.sqrt`。

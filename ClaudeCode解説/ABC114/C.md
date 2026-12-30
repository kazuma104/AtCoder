# ABC114 C - 755

[問題ページ](https://atcoder.jp/contests/abc114/tasks/abc114_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部作る**

## 問題の要約

数字の 7, 5, 3 が全部1回以上使われ、ほかの数字を使わない数を「七五三数」とします。1〜N に何個ありますか。

- N < 10^9

## 考え方

1 から N まで調べると、最大 10^9 回で間に合いません。

逆に、**7, 5, 3 だけでできる数を全部作ります**。9桁以下なので、`3³ + 3⁴ + ... + 3⁹` = 約3万個しかありません。

その中で、3種類の数字を全部使っていて、N 以下のものを数えます。

## 小さい例で確認

入力
```text
400
```

出力
```text
2
```

357 と 375 の2個です。

## コード

```python
from itertools import product

N = int(input())
count = 0
for length in range(3, len(str(N)) + 1):
    for digits in product("357", repeat=length):
        if len(set(digits)) == 3 and int("".join(digits)) <= N:
            count += 1
print(count)
```

計算量：O(3^桁数)

## 間違えやすいところ

- 数字の大きさの比較は、文字列ではなく整数に直して行います。

## 覚えておきたいこと

条件を満たす数が少ないときは、調べるのではなく**作る**。

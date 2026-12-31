# ABC221 C - Select Mul

[問題ページ](https://atcoder.jp/contests/abc221/tasks/abc221_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数字の分け方を全部試す**

## 問題の要約

整数 N の数字を並べ替えて、2つの正の整数に分けます。積の最大値を求めてください。

- N ≤ 10^9

## 考え方

数字は最大で10個なので、それぞれの数字を「1つ目」か「2つ目」のどちらに入れるかは、最大 `2^10` = 1024 通りです。

どちらに入れるかを決めたら、**大きい順**に並べるのが一番大きい数になります。先に数字を大きい順に並べておけば、入れた順がそのまま大きい順になります。

片方が空だったり、0 だけだったりすると、積が 0 になるので、最大値には影響しません。

## 小さい例で確認

入力
```text
1234
```

出力
```text
1312
```

41 × 32 = 1312 です。

## コード

```python
from itertools import product

digits = sorted(input(), reverse=True)
best = 0
for choice in product([0, 1], repeat=len(digits)):
    numbers = ["0", "0"]  # 空にならないように 0 を付けておく
    for d, c in zip(digits, choice):
        numbers[c] += d
    best = max(best, int(numbers[0]) * int(numbers[1]))
print(best)
```

計算量：O(2^桁数 × 桁数)

## 間違えやすいところ

- 大きい順に並べれば、先頭が 0 になるのは「0 だけ」のときだけなので、特別な確認はいりません。

## 覚えておきたいこと

2つに分ける問題は、**1つずつどちらに入れるか**を全部試す。

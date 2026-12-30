# ABC170 D - Not Divisible

[問題ページ](https://atcoder.jp/contests/abc170/tasks/abc170_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：倍数に印を付ける**

## 問題の要約

数列 A の中で、「自分以外のどの数でも割り切れない」数は何個ありますか。

- N ≤ 2×10^5、A_i ≤ 10^6

## 考え方

「割り切れるか」を全部の組で調べると、間に合いません。逆に、数 a から見て、**a の倍数 2a, 3a, 4a, ... に印を付けます**。印の付いた数は、a で割り切れるので失格です。

倍数をたどる回数は、違う数について `10^6 ÷ a` を足したもので、多くても約1400万回です。Python では、スライスを使ってまとめて印を付けると速くなります。

同じ数が2個以上ある場合も、お互いに割り切れるので失格です。

## 小さい例で確認

入力
```text
5
4 6 2 3 3
```

出力
```text
1
```

4 と 6 は 2 で割り切れ、3 は2個あるので、2 だけです。

## コード

```python
from collections import Counter

N = int(input())
A = list(map(int, input().split()))
count = Counter(A)
SIZE = max(A) + 1

bad = bytearray(SIZE)
for a in count:
    if bad[a]:  # もう印がある数の倍数には、印が付いている
        continue
    length = len(range(2 * a, SIZE, a))
    bad[2 * a::a] = b"\x01" * length

print(sum(1 for a, c in count.items() if c == 1 and not bad[a]))
```

計算量：O(最大値 × log(最大値))

## 間違えやすいところ

- 同じ数が複数あるときの処理を忘れやすいです。

## 覚えておきたいこと

「割り切れるか」は、**倍数の側から**印を付ける。

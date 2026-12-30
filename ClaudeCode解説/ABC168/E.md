# ABC168 E - ∙ (Bullet)

[問題ページ](https://atcoder.jp/contests/abc168/tasks/abc168_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：傾きで分類する**

## 問題の要約

N 匹のイワシに (A_i, B_i) があります。`A_i A_j + B_i B_j = 0` の2匹は仲が悪く、同時に選べません。1匹以上選ぶ方法は何通りですか。10^9+7 で割った余りを求めてください。

- N ≤ 2×10^5

## 考え方

条件の式は、ベクトル (A_i, B_i) と (A_j, B_j) が**垂直**であることを表します。

### 向きをそろえる

ベクトルを最大公約数で割り、符号もそろえると、同じ向き（反対向きも含む）のベクトルは、全部同じ組になります。

ある向き (a, b) と仲が悪いのは、垂直な向き (−b, a) だけです。

### 数え方

向きの組ごとに、(a, b) が x 匹、垂直な向きが y 匹なら、選び方は「片方だけから選ぶ」しかありません。

```
2^x + 2^y − 1 通り（−1 は、どちらも選ばない場合を2回数えた分）
```

全部の組について掛けます。

### (0, 0) の扱い

(0, 0) は**全員と仲が悪い**ので、1匹だけで選ぶしかありません。z 匹いれば z 通りです。

最後に、1匹も選ばない場合の1を引いて、z を足します。

## 小さい例で確認

入力
```text
3
1 1
1 -1
0 0
```

出力
```text
3
```

1匹だけ選ぶ3通りです。

## コード

```python
import sys
from math import gcd
from collections import Counter
input = sys.stdin.readline

N = int(input())
MOD = 10**9 + 7


def normalize(a, b):
    # a > 0、または a = 0 で b > 0 になるように符号をそろえる
    if a < 0 or (a == 0 and b < 0):
        return -a, -b
    return a, b


count = Counter()
zero = 0
for _ in range(N):
    a, b = map(int, input().split())
    if a == 0 and b == 0:
        zero += 1
    else:
        g = gcd(a, b)
        count[normalize(a // g, b // g)] += 1

ans = 1
done = set()
for (a, b), x in count.items():
    if (a, b) in done:
        continue
    other = normalize(-b, a)  # 垂直な向き
    y = count.get(other, 0)
    done.add(other)
    ans = ans * (pow(2, x, MOD) + pow(2, y, MOD) - 1) % MOD
print((ans - 1 + zero) % MOD)
```

計算量：O(N log(最大値))

## 間違えやすいところ

- 傾きを小数で計算すると、10^18 の大きさでは誤差で間違えます。

## 覚えておきたいこと

向きの比較は、**最大公約数で割って符号をそろえた整数の組**で行う。

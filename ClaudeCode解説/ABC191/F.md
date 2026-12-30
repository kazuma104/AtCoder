# ABC191 F - GCD or MIN

[問題ページ](https://atcoder.jp/contests/abc191/tasks/abc191_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：約数ごとに最大公約数を計算**

## 問題の要約

N 個の数から2つ消して、最大公約数か小さい方を書く操作を、1つになるまで行います。最後に残る数は何通りありますか。

- N ≤ 2000、A_i ≤ 10^9

## 考え方

### 残る数の形

最後に残る数は、いくつかの数の**最大公約数**です。また、操作で数は大きくならないので、**全体の最小値以下**です。

逆に、いくつかの数の最大公約数 g が最小値以下なら、必ず作れます（その数を最大公約数でまとめ、残りは「小さい方」を選べばよい）。

だから、「最小値以下で、いくつかの数の最大公約数になる数」を数えます。

### 数え方

候補は、どれかの数の約数だけです。約数 d について、「d の倍数を全部集めた最大公約数」が d と同じなら、d は作れます。

辞書を使って、それぞれの数の約数 d ごとに `g[d] = gcd(g[d], その数)` を更新します。

約数を探すには、1 〜 31622 で割り切れるかを numpy でまとめて調べます。

## 小さい例で確認

入力
```text
3
6 9 12
```

出力
```text
2
```

最小は6。6 と 3（6と9の最大公約数）の2通りです。

## コード

```python
import numpy as np
from math import gcd

N = int(input())
A = list(map(int, input().split()))
low = min(A)
candidates = np.arange(1, int(max(A)**0.5) + 2)

group = {}  # 約数 d → d の倍数の最大公約数
for a in set(A):
    small = candidates[a % candidates == 0].tolist()
    for d in set(small + [a // d for d in small]):
        if d <= low:
            group[d] = gcd(group.get(d, 0), a)
print(sum(1 for d, g in group.items() if d == g))
```

計算量：O(N√A)

## 間違えやすいところ

- 最小値より大きい最大公約数は、最後に残せません。

## 覚えておきたいこと

「何かの最大公約数になる数」は、**その倍数を全部集めて**調べる。

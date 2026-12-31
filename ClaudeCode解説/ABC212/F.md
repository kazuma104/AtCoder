# ABC212 F - Greedy Takahashi

[問題ページ](https://atcoder.jp/contests/abc212/tasks/abc212_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：バスの乗り継ぎをダブリング**

## 問題の要約

M 本のバスがあります。高橋くんは、今の都市から次に出るバスに必ず乗ります。質問ごとに、時刻 X に都市 Y から始めたとき、時刻 Z にどこにいるかを答えてください。

- N, M, Q ≤ 10^5

## 考え方

### 次に乗るバスは決まっている

バス i を降りた後、次に乗るバスは、「都市 B_i を、時刻 T_i 以降に出る最初のバス」と1つに決まります。都市ごとにバスを出発の順に並べて、二分探索で見つけます。

### ダブリング

1本ずつ乗り継ぐと、最大で10万回かかります。そこで、「バス i から `2^k` 回乗り継いだ先のバス」を表にしておきます。

```
next[k+1][i] = next[k][ next[k][i] ]
```

### 質問に答える

1. 都市 Y を時刻 X 以降に出る最初のバスを探す。なければ（または、出発が Z 以降なら）ずっと Y にいる
2. 大きい k から順に、「2^k 回乗り継いだ先のバスの出発が Z より前」なら進む。すると、Z より前に出発する最後のバスが分かる
3. そのバスの到着が Z 以降なら、バスに乗っている。そうでなければ、着いた都市にいる

ダブリングの表は numpy で作り、質問も全部まとめて進めます。

## 小さい例で確認

入力
```text
3 2 3
1 2 1 3
2 3 4 6
1 1 2
1 1 4
3 1 5
```

出力
```text
1 2
2
1
```

時刻2はバスの中、時刻4は都市2で待っています。3つ目は、バスがもう出てしまいました。

## コード

```python
import sys
import numpy as np
from bisect import bisect_left

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, Q = data[:3].tolist()
buses = data[3:3 + 4 * M].reshape(M, 4)
asks = data[3 + 4 * M:].reshape(Q, 3)
buses = buses[np.argsort(buses[:, 2])]  # 出発の順

leave = [[] for _ in range(N + 1)]  # 都市ごとの、出発の時刻
number = [[] for _ in range(N + 1)]  # 都市ごとの、バスの番号
for i, (a, s) in enumerate(zip(buses[:, 0].tolist(), buses[:, 2].tolist())):
    leave[a].append(s)
    number[a].append(i)


def first_bus(city, time):
    # city を time 以降に出る最初のバス。なければ番号 M
    i = bisect_left(leave[city], time)
    return number[city][i] if i < len(leave[city]) else M


step = [first_bus(b, t) for b, t in zip(buses[:, 1].tolist(), buses[:, 3].tolist())]
table = [np.array(step + [M])]
for _ in range(16):
    table.append(table[-1][table[-1]])
S = np.append(buses[:, 2], 10**18)  # 番号 M は、永遠に来ないバス

Y, Z = asks[:, 1], asks[:, 2]
now = np.array([first_bus(y, x) for x, y in zip(asks[:, 0].tolist(), Y.tolist())])
stay = S[now] >= Z  # 1本も乗らない
for jump in reversed(table):
    to = jump[now]
    now = np.where(S[to] < Z, to, now)

buses = buses.tolist()
out = []
for i, y, z, s in zip(now.tolist(), Y.tolist(), Z.tolist(), stay.tolist()):
    if s:
        out.append(str(y))
    else:
        a, b, _, t = buses[i]
        out.append(f"{a} {b}" if z <= t else str(b))
print("\n".join(out))
```

計算量：O((M + Q) log M)

## 間違えやすいところ

- バスは「時刻 S+0.5」に出るので、時刻 S ちょうどには間に合い、時刻 Z = S のときはまだ都市にいます。

## 覚えておきたいこと

「次」が1つに決まる動きは、**2^k 回先の表**（ダブリング）で一気に進める。

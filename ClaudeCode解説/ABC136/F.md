# ABC136 F - Enclosed Points

[問題ページ](https://atcoder.jp/contests/abc136/tasks/abc136_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：含まれない場合を引く**

## 問題の要約

平面に N 個の点があります。空でない部分集合 T ごとに、T を囲む最小の長方形に入る点の個数を数えます。全部の T についての合計を、998244353 で割った余りで求めてください。

- N ≤ 2×10^5、x も y も全部違う

## 考え方

### 点ごとに考える

点 P が長方形に入る部分集合 T の数を数えて、全部の点で合計します。

**P を選ぶ場合**：必ず入ります。残りは自由なので `2^(N−1)` 通りです。

**P を選ばない場合**：入らない場合を引きます。P のまわりを、左下 a 個、左上 b 個、右下 c 個、右上 d 個に分けます。P が入らないのは、選んだ点が全部「左」「右」「上」「下」のどれかに偏っているときです。

- 左だけ：`2^(a+b)`、右だけ：`2^(c+d)`、下だけ：`2^(a+c)`、上だけ：`2^(b+d)`
- 引きすぎた分（1つの角だけ）を戻す：`2^a + 2^b + 2^c + 2^d`
- 空集合の分の調整：−1

```
入る数 = 2^(N−1) − (左 + 右 + 上 + 下) + (4つの角) − 1
```

### 左下の個数 a

点を x の順に見ると、左の点の数はすぐに分かります。その中で y が小さいものの個数は、**BIT**（フェニック木）で数えます。b, c, d は引き算で求まります。

## 小さい例で確認

入力
```text
2
0 0
1 1
```

出力
```text
4
```

1点だけの集合が2つで1個ずつ、2点の集合が1つで2個。合計4です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
points = sorted(tuple(map(int, input().split())) for _ in range(N))
order = {y: i for i, y in enumerate(sorted(y for x, y in points), start=1)}
MOD = 998244353

power = [1] * (N + 1)  # 2 の累乗
for i in range(N):
    power[i + 1] = power[i] * 2 % MOD

tree = [0] * (N + 1)
ans = 0
for left, (x, y) in enumerate(points):  # left = 左にある点の数
    rank = order[y]
    a = 0  # 左下の点の数
    i = rank
    while i > 0:
        a += tree[i]
        i -= i & -i
    i = rank
    while i <= N:
        tree[i] += 1
        i += i & -i
    below = rank - 1
    b = left - a  # 左上
    c = below - a  # 右下
    d = N - 1 - left - c  # 右上
    ans += 2 * power[N - 1] - 1
    ans -= power[left] + power[N - 1 - left] + power[below] + power[N - 1 - below]
    ans += power[a] + power[b] + power[c] + power[d]
print(ans % MOD)
```

計算量：O(N log N)

## 間違えやすいところ

- P を選ぶ場合と選ばない場合の、両方を数えます。

## 覚えておきたいこと

合計は**1つの点が何回数えられるか**で考え、数えにくいときは**入らない場合を引く**。

# ABC128 E - Roadwork

[問題ページ](https://atcoder.jp/contests/abc128/tasks/abc128_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：近い順に決める**

## 問題の要約

道路の位置 X_i が、時刻 S_i − 0.5 から T_i − 0.5 まで通行止めになります。Q 人が時刻 D_j に座標 0 を出発し、速さ1で歩きます。それぞれ、止まるまでに進む距離を求めてください（止まらなければ −1）。

- N, Q ≤ 2×10^5

## 考え方

### どの人が止められるか

時刻 D に出発した人が X に着くのは、時刻 D + X です。工事に当たる条件は、

```
S − X ≤ D < T − X
```

D は小さい順に並んでいるので、当たる人は**連続した範囲**になり、二分探索で求まります。

### 近い工事から決める

それぞれの人は、当たる工事の中で**一番近い**ものに止められます。そこで、工事を X の小さい順に見て、範囲の中で「まだ決まっていない人」の答えを X にします。

一度決まった人は、もう変わりません。決まった人を飛ばすために、`skip[i]` =「i 以降で、まだ決まっていない最初の人」を Union-Find のように管理します。どの人も1回しか決まらないので、全体で速く終わります。

## 小さい例で確認

入力
```text
2 3
1 3 2
2 9 4
0
1
3
```

出力
```text
2
4
4
```

X=2 の工事は −1 ≤ D < 1 の人を、X=4 の工事は −2 ≤ D < 5 の残りの人を止めます。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

N, Q = map(int, input().split())
works = [tuple(map(int, input().split())) for _ in range(N)]
D = [int(input()) for _ in range(Q)]

ans = [-1] * Q
skip = list(range(Q + 1))  # まだ決まっていない人を探すため


def find(i):
    while skip[i] != i:
        skip[i] = skip[skip[i]]
        i = skip[i]
    return i


for S, T, X in sorted(works, key=lambda w: w[2]):  # 近い順
    end = bisect_left(D, T - X)
    i = find(bisect_left(D, S - X))
    while i < end:
        ans[i] = X
        skip[i] = i + 1  # 次からは飛ばす
        i = find(i + 1)
print("\n".join(map(str, ans)))
```

計算量：O((N + Q) log(N + Q))

## 間違えやすいところ

- 決まった人を飛ばさずに毎回全部見ると、O(NQ) になってしまいます。

## 覚えておきたいこと

「一番近いもの」を答えるなら、**近い順に塗り、塗った所は二度と塗らない**。

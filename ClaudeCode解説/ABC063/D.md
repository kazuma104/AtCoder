# ABC063 D - Widespread

[問題ページ](https://atcoder.jp/contests/abc063/tasks/arc075_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二分探索**

## 問題の要約

N 体の魔物がいます。1回の爆発で、中心の魔物に A、ほかの全部に B のダメージを与えます（A > B）。全部倒す最小の回数を求めてください。

- N ≤ 10^5

## 考え方

### 回数を決め打つ

「T 回の爆発で全部倒せるか？」を考えます。T が大きいほど楽なので、最小の T を**二分探索**で探せます。

### 判定の方法

T 回爆発すると、どの魔物も最低 `B × T` のダメージを受けます。中心になった回は、さらに `A − B` だけ余分に受けると考えます。

残りの体力が h − B×T > 0 の魔物は、中心にする必要があります。必要な回数は `(h − B×T) ÷ (A − B)` の切り上げです。

全部の魔物の必要な回数を足して、T 以下なら倒せます。

## 小さい例で確認

入力
```text
4 5 3
8
7
4
2
```

出力
```text
2
```

2回なら、全員に6のダメージ。残りは 2 と 1 で、それぞれ1回ずつ中心にすれば（+2）倒せます。

## コード

```python
import sys
input = sys.stdin.readline

N, A, B = map(int, input().split())
h = [int(input()) for _ in range(N)]
extra = A - B  # 中心にしたとき、余分に与えるダメージ


def possible(T):
    need = 0
    for x in h:
        rest = x - B * T
        if rest > 0:
            need += (rest + extra - 1) // extra  # 切り上げ
    return need <= T


ng, ok = 0, 10**9
while ok - ng > 1:
    mid = (ok + ng) // 2
    if possible(mid):
        ok = mid
    else:
        ng = mid
print(ok)
```

計算量：O(N log(10^9))

## 間違えやすいところ

- 「一番体力の多い魔物を狙う」ことを1回ずつ再現すると、回数が最大 10^9 になり間に合いません。

## 覚えておきたいこと

「最小の回数」は**二分探索**。全員に共通の分を先に引くと、判定が簡単になる。

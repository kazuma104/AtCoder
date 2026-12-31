# ABC170 E - Smart Infants

[問題ページ](https://atcoder.jp/contests/abc170/tasks/abc170_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：削除を後回しにするヒープ**

## 問題の要約

N 人の幼児が幼稚園に所属し、それぞれレートがあります。Q 回の転園のたびに、「幼稚園ごとの最大レート」の最小値を答えてください。

- N, Q ≤ 2×10^5

## 考え方

必要なのは、次の2つです。

- 幼稚園ごとの最大値 → 幼稚園ごとに、大きい順のヒープ
- それらの最小値 → 全体で1つ、小さい順のヒープ

ヒープは、途中のものを消すのが苦手です。そこで、**消すのを後回し**にします。取り出そうとしたとき、その情報が古ければ捨てます。

### 古いかどうかの判定

- 幼稚園のヒープの先頭の幼児が、今その幼稚園にいなければ、捨てる
- 全体のヒープの先頭 (レート, 幼稚園) が、今のその幼稚園の最大値と違えば、捨てる

転園のたびに、関係する2つの幼稚園の最大値を、全体のヒープに入れ直します。

CPython では時間がかかるので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
3 1
5 1
7 1
4 2
2 2
```

出力
```text
5
```

転園後は、幼稚園1の最大が 5、幼稚園2の最大が 7 なので、最小は 5 です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, Q = map(int, input().split())
SIZE = 2 * 10**5 + 1
rate = [0] * (N + 1)
place = [0] * (N + 1)  # 今いる幼稚園
schools = [[] for _ in range(SIZE)]
for i in range(1, N + 1):
    rate[i], place[i] = map(int, input().split())
    heappush(schools[place[i]], (-rate[i], i))


def strongest(s):
    # 幼稚園 s の最大レート（誰もいなければ 0）
    heap = schools[s]
    while heap and place[heap[0][1]] != s:  # もういない幼児
        heappop(heap)
    return -heap[0][0] if heap else 0


tops = []
for s in range(SIZE):
    if schools[s]:
        heappush(tops, (strongest(s), s))

for _ in range(Q):
    c, d = map(int, input().split())
    old = place[c]
    place[c] = d
    heappush(schools[d], (-rate[c], c))
    for s in (old, d):
        value = strongest(s)
        if value > 0:
            heappush(tops, (value, s))
    while tops[0][0] != strongest(tops[0][1]):  # 古い情報
        heappop(tops)
    print(tops[0][0])
```

計算量：O((N + Q) log(N + Q))

## 間違えやすいところ

- 誰もいなくなった幼稚園は、最小値の計算に入れません。

## 覚えておきたいこと

ヒープからの削除は、**取り出すときに古いものを捨てる**。

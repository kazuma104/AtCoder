# ABC312 F - Cans and Openers

[問題ページ](https://atcoder.jp/contests/abc312/tasks/abc312_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：缶切りは、なくなったときだけ取る**

## 問題の要約

N 個の品物は、「缶切りのいらない缶（満足度 X）」「缶切りのいる缶（満足度 X）」「缶切り（X 個の缶に使える）」のどれかです。M 個選んで、満足度の合計を最大にしてください。

- N ≤ 2×10^5

## 考え方

### 2つのグループに分ける

- グループ1：缶切りのいらない缶。k 個選ぶなら、満足度の大きい順
- グループ2：缶切りのいる缶と、缶切り

### グループ2から k 個選ぶ

缶は満足度の大きい順に、缶切りは使える回数の多い順に使います。

缶切りの残りの回数がなくなったときだけ、次の缶切りを取り、そうでなければ缶を取ります。こうすると、k 個選んだときの満足度の最大が、k = 0, 1, 2, … の順に全部求まります（缶切りを取っても満足度は増えない）。

### 合わせる

グループ1から `M − k` 個、グループ2から k 個を選ぶ全部の場合を試し、最大を答えます。品物が足りないときは、満足度が増えないものとして、同じ値を続けておきます。

## 小さい例で確認

入力
```text
8 4
0 6
0 6
1 3
1 5
1 15
2 1
2 10
2 100
```

出力
```text
27
```

6 + 6 + 15 と、缶切り1つです。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
items = [[], [], []]
for _ in range(N):
    t, x = map(int, input().split())
    items[t].append(x)
for group in items:
    group.sort(reverse=True)

one = [0]
for x in items[0][:M]:
    one.append(one[-1] + x)
one += [one[-1]] * (M + 1 - len(one))

two = [0]
uses = 0  # 缶切りを使える残りの回数
i = 0  # 次の缶切り
for x in items[1]:
    if uses == 0:
        if i == len(items[2]):
            break
        uses = items[2][i]
        i += 1
        two.append(two[-1])
    two.append(two[-1] + x)
    uses -= 1
two = two[:M + 1]
two += [two[-1]] * (M + 1 - len(two))
print(max(one[M - k] + two[k] for k in range(M + 1)))
```

計算量：O(N log N)

## 間違えやすいところ

- 缶切りが足りなければ、缶切りのいる缶は全部は開けられません。

## 覚えておきたいこと

2つのグループから合計 M 個選ぶなら、**グループごとに「k 個選んだ最大」を作って合わせる**。

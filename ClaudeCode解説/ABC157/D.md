# ABC157 D - Friend Suggestions

[問題ページ](https://atcoder.jp/contests/abc157/tasks/abc157_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：グループの人数から引く**

## 問題の要約

N 人の間に、友達関係とブロック関係があります。人 a の「友達候補」は、友達をたどって行けて、友達でもブロックでもない人です。それぞれの人の友達候補の数を答えてください。

- N, M, K ≤ 10^5

## 考え方

友達をたどって行ける人は、同じ**グループ**にいる人です。グループは Union-Find で求めます。

人 a の友達候補の数は、

```
グループの人数 − 1（自分） − 友達の数 − 同じグループにいるブロックの相手の数
```

友達は必ず同じグループにいますが、ブロックの相手は**同じグループにいるときだけ**引きます。

## 小さい例で確認

入力
```text
4 3 1
1 2
2 3
3 4
1 3
```

出力
```text
1 1 0 2
```

全員同じグループです。1は 4−1−1−1 = 1、2は 4−1−2 = 1、3は 4−1−2−1 = 0、4は 4−1−1 = 2 です。

## コード

```python
import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())
parent = list(range(N + 1))
size = [1] * (N + 1)


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


minus = [1] * (N + 1)  # 引く人数（最初は自分の分）
for _ in range(M):
    a, b = map(int, input().split())
    minus[a] += 1
    minus[b] += 1
    a, b = find(a), find(b)
    if a != b:
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]

for _ in range(K):
    c, d = map(int, input().split())
    if find(c) == find(d):
        minus[c] += 1
        minus[d] += 1

print(*[size[find(i)] - minus[i] for i in range(1, N + 1)])
```

計算量：O((N + M + K) log N)

## 間違えやすいところ

- 別のグループのブロック相手を引くと、少なくなりすぎます。

## 覚えておきたいこと

「条件に合う人」は、**全体から、合わない人を引く**。

# ABC216 G - 01Sequence

[問題ページ](https://atcoder.jp/contests/abc216/tasks/abc216_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右端の順に、できるだけ右へ置く**

## 問題の要約

0 と 1 の列 A を作ります。「L_i〜R_i に 1 が X_i 個以上」という M 個の条件を全部満たし、1 の数が最小のものを1つ答えてください。

- N, M ≤ 2×10^5

## 考え方

条件を**右端 R の小さい順**に見ます。

ある条件で 1 が足りないとき、足りない分だけ新しく 1 を置きます。このとき、範囲の中の**できるだけ右**に置くのが最善です。後の条件は R がもっと右にあるので、右に置くほど、後の条件でも数えてもらいやすいからです。

- 範囲の中の 1 の数 → **BIT** で数える
- 「R 以下で、まだ 0 の、一番右の場所」→ 場所を順に**スタック**に積んでおき、上から取り出す

## 小さい例で確認

入力
```text
4 2
1 3 1
2 4 2
```

出力
```text
0 0 1 1
```

最初に3番目、次に足りない1個を4番目に置きます。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
rules = [[] for _ in range(N + 1)]  # 右端ごとの条件
for _ in range(M):
    l, r, x = map(int, input().split())
    rules[r].append((l, x))

A = [0] * (N + 1)
tree = [0] * (N + 1)
total = 0  # 置いた 1 の数
free = []  # まだ 0 の場所
for r in range(1, N + 1):
    free.append(r)
    for l, x in rules[r]:
        before = 0  # l より左の 1 の数
        i = l - 1
        while i > 0:
            before += tree[i]
            i -= i & -i
        for _ in range(x - (total - before)):
            p = free.pop()  # 一番右の空き
            A[p] = 1
            total += 1
            while p <= N:
                tree[p] += 1
                p += p & -p
print(*A[1:])
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 左端の順に見て左から置くなど、向きを間違えると最小になりません。

## 覚えておきたいこと

区間の条件は、**右端の順に見て、できるだけ右に**置く。

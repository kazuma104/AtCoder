# ABC323 C - World Tour Finals

[問題ページ](https://atcoder.jp/contests/abc323/tasks/abc323_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：点数の高い問題から解く**

## 問題の要約

N 人の参加者が、M 問（点数 A_i）のうちいくつかを解いています。総合得点は、解いた問題の点数の合計に、自分の番号 i を足したものです。それぞれの人が、ほかの全員の今の得点を上回るために、あと最小で何問解けばよいか答えてください。

- N, M ≤ 100

## 考え方

まず、全員の今の得点を計算します。

それぞれの人について、「自分以外の最高点」を求めます。それを上回るまで、まだ解いていない問題を**点数の高い順**に解いていきます。

同じ問題数なら、高い点数から解くのが一番得点が増えるので、これが最小です。

## 小さい例で確認

入力
```text
3 4
1000 500 700 2000
xxxo
ooxx
oxox
```

出力
```text
0
1
1
```

今の得点は 2001, 1502, 1703 です。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
S = [input() for _ in range(N)]
score = [i + 1 + sum(a for a, c in zip(A, S[i]) if c == "o") for i in range(N)]
for i in range(N):
    goal = max(score[:i] + score[i + 1:])
    rest = sorted((a for a, c in zip(A, S[i]) if c == "x"), reverse=True)
    now = score[i]
    count = 0
    while now <= goal:
        now += rest[count]
        count += 1
    print(count)
```

計算量：O(N(N + M log M))

## 間違えやすいところ

- 自分の得点は、くらべる相手に入れません。

## 覚えておきたいこと

「最小の個数で合計を増やす」は、**大きいものから**選ぶ。

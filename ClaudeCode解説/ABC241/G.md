# ABC241 G - Round Robin

[問題ページ](https://atcoder.jp/contests/abc241/tasks/abc241_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りの試合の結果を入れかえていく**

## 問題の要約

N 人の総当たり戦で、M 試合が終わっています。最後に単独優勝（勝ち数がほかの全員より多い）できる可能性のある人を全部答えてください。

- N ≤ 50

## 考え方

### 1人を決めて考える

人 p が優勝できるか調べるときは、p が**残りの試合に全部勝つ**とするのが一番良いです。このときの勝ち数を w とすると、ほかの全員を **w − 1 勝以下**に抑えられればよいです。

### 残りの試合の割り当て

ほかの人同士の残りの試合を、まず「今の勝ち数が少ない方が勝つ」と仮に決めます。

勝ちすぎの人 i がいたら、結果を入れかえて勝ちを減らします。

- i が j に勝つ試合を、j の勝ちに変える → i は1減り、j は1増える
- j も限界なら、j が k に勝つ試合をさらに変える …

「i から、勝った試合をたどって、まだ余裕のある人」までの道を**幅優先探索**で探し、道の試合を全部入れかえます。道がなければ、p の優勝は無理です。これは**最大流**と同じ考え方です。

## 小さい例で確認

入力
```text
3 1
1 2
```

出力
```text
1 3
```

2 は1敗していて最大でも1勝なので、単独で一番にはなれません。

## コード

```python
def main():
    N, M = map(int, input().split())
    win = [[0] * N for _ in range(N)]  # 終わった試合
    for _ in range(M):
        w, l = map(int, input().split())
        win[w - 1][l - 1] = 1

    def possible(p):
        count = [sum(row) for row in win]
        limit = N - 1 - sum(win[i][p] for i in range(N)) - 1
        free = [[0] * N for _ in range(N)]  # 仮の結果（変えてよい試合）
        for i in range(N):
            for j in range(i):
                if i != p and j != p and not win[i][j] and not win[j][i]:
                    a, b = (i, j) if count[i] <= count[j] else (j, i)
                    free[a][b] = 1
                    count[a] += 1
        for i in range(N):
            while i != p and count[i] > limit:
                # 余裕のある人を探す
                before = [-1] * N
                before[i] = i
                queue = [i]
                goal = -1
                for v in queue:
                    if count[v] < limit:
                        goal = v
                        break
                    for to in range(N):
                        if free[v][to] and before[to] < 0:
                            before[to] = v
                            queue.append(to)
                if goal < 0:
                    return False
                count[i] -= 1
                count[goal] += 1
                v = goal
                while v != i:  # 道の試合の結果を入れかえる
                    u = before[v]
                    free[u][v] = 0
                    free[v][u] = 1
                    v = u
        return True

    print(*[p + 1 for p in range(N) if possible(p)])


main()
```

計算量：O(N × 試合数 × N²)（実際はずっと少ない）

## 間違えやすいところ

- 「単独」優勝なので、ほかの人は w ではなく w − 1 勝以下です。

## 覚えておきたいこと

「1人の限界を守りながら割り当てる」は、**最大流**（足りなければ順に入れかえる）。

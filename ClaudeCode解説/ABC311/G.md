# ABC311 G - One More Grid Task

[問題ページ](https://atcoder.jp/contests/abc311/tasks/abc311_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行の範囲を決めて、列ごとの最小をまとめる**

## 問題の要約

N×M のマスに数が書かれています。長方形を1つ選んで、`（中の数の合計）×（中の数の最小値）` を最大にしてください。

- N, M ≤ 300

## 考え方

### 行の範囲を決める

使う行を、上端 t から下端 b までと決めます。すると、列ごとに、

- `low[j]` = その範囲の、列 j の最小値
- `S[j]` = その範囲の、列 0〜j−1 の合計

が分かります。b を1つ増やすとき、low も S も1行分だけ直せばよいです。

### 列の範囲を決める

1つの列 j の low[j] を全体の最小値と決めると、列の範囲は、「low が low[j] 以上である限り、左右にできるだけ広げる」のが最善です。

これは、ヒストグラムの中の最大の長方形を求めるのと同じ方法で、**スタック**を使えば、1つの行の範囲につき O(M) で済みます。

全体で `N²/2 × M` = 1350万回です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3
5 4 3
4 3 2
3 2 1
```

出力
```text
48
```

左上の 2×2 は 16 × 3 = 48 です。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(N)]
    best = 0
    for t in range(N):
        low = [10**9] * M
        column = [0] * M  # 列ごとの合計
        for b in range(t, N):
            row = A[b]
            stack_low = [0]  # 小さい順に並ぶ最小値
            stack_sum = [0]  # その最小値で使える範囲の左端までの合計
            total = 0
            for j in range(M):
                x = row[j]
                column[j] += x
                if x < low[j]:
                    low[j] = x
                x = low[j]
                left = total
                while stack_low[-1] >= x:
                    y = stack_low.pop()
                    left = stack_sum.pop()
                    if y * (total - left) > best:
                        best = y * (total - left)
                stack_low.append(x)
                stack_sum.append(left)
                total += column[j]
            for y, left in zip(stack_low, stack_sum):
                if y * (total - left) > best:
                    best = y * (total - left)
    print(best)


main()
```

計算量：O(N² M)

## 間違えやすいところ

- 最小値が大きくても、マスが少ないと合計が小さくなります。両方を考えます。

## 覚えておきたいこと

長方形の問題は、**行の範囲を全部試して、列の1次元の問題**に直す。「最小値 × 広さ」はスタックで解く。

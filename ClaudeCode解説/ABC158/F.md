# ABC158 F - Removing Robots

[問題ページ](https://atcoder.jp/contests/abc158/tasks/abc158_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右から決めるDP**

## 問題の要約

数直線上のロボット i を起動すると、右へ D_i 進み、途中で触れたロボットも起動します（連鎖します）。動いたロボットは消えます。残るロボットの組み合わせは何通りありますか。998244353 で割った余りを求めてください。

- N ≤ 2×10^5

## 考え方

### 右から考える

座標の順に並べます。ロボット i を起動すると、i から始まる**連続した範囲**が消えます。消えない最初のロボットを `next[i]` とします。

`dp[i]` を「i 番目以降だけを考えたときの組み合わせの数」とすると、

- i を残す → `dp[i+1]` 通り
- i が消える（i を起動する）→ `next[i]` より前は全部消え、残りは `dp[next[i]]` 通り

```
dp[i] = dp[i+1] + dp[next[i]]
```

### next の求め方

右から順に計算します。j = i+1 から始めて、j が i の届く範囲にあれば、j も動くので `j = next[j]` に飛びます。届かなくなった所が `next[i]` です。

一度飛び越えたロボットは、もう見ることがないので、全体で O(N) です。

## 小さい例で確認

入力
```text
3
1 5
3 3
10 1
```

出力
```text
6
```

1つ目を起動すると2つ目も消えます。(両方残る・2つ目だけ消える・両方消える) × (3つ目が残る・消える) = 6 通りです。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
robots = sorted(tuple(map(int, input().split())) for _ in range(N))
MOD = 998244353

next_robot = [0] * N
dp = [0] * N + [1]
for i in range(N - 1, -1, -1):
    x, d = robots[i]
    j = i + 1
    while j < N and robots[j][0] < x + d:  # j も動く
        j = next_robot[j]
    next_robot[i] = j
    dp[i] = (dp[i + 1] + dp[j]) % MOD
print(dp[0])
```

計算量：O(N log N)

## 間違えやすいところ

- 触れるのは `X_i + D_i` **未満**の範囲です。ちょうどの位置は含みません。

## 覚えておきたいこと

右にしか影響しないなら、**右から順に**決める。

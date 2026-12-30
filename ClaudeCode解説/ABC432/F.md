# ABC432 F - Candy Redistribution

[問題ページ](https://atcoder.jp/contests/abc432/tasks/abc432_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：合計が 0 のグループを、できるだけ多く作る**

## 問題の要約

子供 i は飴を A_i 個持っています。「1人から別の1人へ、好きな個数渡す」操作で、全員同じ個数にします。最小の操作の列を求めてください（できなければ −1）。

- N ≤ 20

## 考え方

平均を m とし、`D_i = A_i − m`（多すぎる分、足りない分はマイナス）とします。平均が整数でなければ、できません。

### グループに分ける

操作を辺と考えると、つながった子供のグループごとに、D の合計は 0 です。k 人のグループは、`k − 1` 回の操作で全員をそろえられます（1回で、少なくとも1人が終わり、最後の1回で2人終わる）。k 人をつなぐには、少なくとも k − 1 回必要なので、これが最小です。

だから、答えは `N − （グループの数）` で、**合計が 0 のグループを、できるだけ多く**作ればよいです。

### ビット DP

`dp[S]` = 集合 S の子供を1人ずつ順に加えて来たとき、途中で「合計が 0」になった回数の最大。

```
dp[S] = max_i dp[S から i を除いたもの] + （S の合計が 0 なら 1）
```

合計が 0 になるたびに、1つのグループが終わったと考えます。最後の集合から逆にたどれば、グループが分かります。

`2^20 × 20` = 2千万回です。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
5 1 4 2
```

出力
```text
2
1 2 2
3 4 1
```

平均は 3 で、差は 2, −2, 1, −1 です。2 つのグループに分かれます。

## コード

```python
def main():
    N = int(input())
    A = list(map(int, input().split()))
    if sum(A) % N != 0:
        print(-1)
        return
    m = sum(A) // N
    D = [a - m for a in A]
    total = [0]
    for d in D:
        total += [t + d for t in total]
    full = (1 << N) - 1
    dp = [0] * (full + 1)
    for s in range(1, full + 1):
        best = 0
        x = s
        while x:
            y = x & (x - 1)
            c = dp[s ^ x ^ y]  # 一番下の 1 を除いた集合
            if c > best:
                best = c
            x = y
        if total[s] == 0:
            best += 1
        dp[s] = best
    # 逆にたどって、グループに分ける
    groups = []
    s = full
    while s:
        if total[s] == 0:
            groups.append([])
        want = dp[s] - (total[s] == 0)
        for i in range(N):
            if s >> i & 1 and dp[s ^ (1 << i)] == want:
                groups[-1].append(i)
                s ^= 1 << i
                break
    out = []
    for g in groups:
        give = [i for i in g if D[i] > 0]
        take = [i for i in g if D[i] < 0]
        while give:
            x, y = give[-1], take[-1]
            z = min(D[x], -D[y])
            out.append((x + 1, y + 1, z))
            D[x] -= z
            D[y] += z
            if D[x] == 0:
                give.pop()
            if D[y] == 0:
                take.pop()
    print(len(out))
    for x in out:
        print(*x)


main()
```

計算量：O(2^N N)

## 間違えやすいところ

- 最初から平均と同じ子は、1人で「合計 0 のグループ」になります。

## 覚えておきたいこと

やりとりの最小の回数は、**N − （合計 0 のグループの最大の数）**。

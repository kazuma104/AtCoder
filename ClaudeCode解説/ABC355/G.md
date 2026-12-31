# ABC355 G - Baseball

[問題ページ](https://atcoder.jp/contests/abc355/tasks/abc355_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数の制限を、1つ選ぶごとの料金に変える（エイリアンDP）**

## 問題の要約

1〜N から K 個の数 x を選びます。y が P_y に比例する確率で選ばれ、一番近い x との距離がスコアになります。スコアの期待値の最小値（P の合計を掛けたもの）を求めてください。

- N ≤ 5×10^4、P の合計 ≤ 10^5

## 考え方

### 隣同士の間の費用

選んだ数を小さい順に並べると、隣り合う l < r の間の y は、近い方へ行きます。その費用 `cost(l, r)` は、P の累積和と、`y × P_y` の累積和を使って O(1) で計算できます。

両はしにも、遠くに番兵を置いて、「左はしより左」「右はしより右」の費用も同じ形にします。

### 個数の制限を料金にする

「ちょうど K 個」の DP は `N × K` の状態になり、多すぎます。

選ぶ個数を増やすと費用は減りますが、減り方はだんだん小さくなります（**凸**）。そこで、1つ選ぶごとに料金 λ を払うことにし、個数の制限をなくします。λ が大きいと個数は減り、小さいと増えます。λ を**二分探索**して、個数が K になるように調整します（**エイリアンDP**、ラグランジュ緩和）。

最後に、`（料金込みの最小） − λ × K` が答えです。

### 料金つきの DP

```
dp[r] = min_l ( dp[l] + cost(l, r) ) + λ
```

この cost は、「一番よい l は、r とともに右に動く」という性質（モンジュ性）があるので、「どの l が、どの範囲の r で一番よいか」を両端キューで管理すれば、1回 O(N log N) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 2
1 1 1 1 1
```

出力
```text
3
```

2 と 4 を選べば、1, 3, 5 が距離 1 です。

## コード

```python
def main():
    N, K = map(int, input().split())
    P = [0] + list(map(int, input().split())) + [0]
    S = [0] * (N + 2)  # P の累積和
    T = [0] * (N + 2)  # y P_y の累積和
    for y in range(1, N + 2):
        S[y] = S[y - 1] + P[y]
        T[y] = T[y - 1] + y * P[y]

    def cost(l, r):  # l と r の間（0 と N+1 は番兵）
        if l == 0:
            if r == N + 1:
                return 1 << 60
            return r * S[r] - T[r]  # 全部 r へ
        if r == N + 1:
            return (T[N] - T[l]) - l * (S[N] - S[l])  # 全部 l へ
        m = (l + r) // 2
        return (T[m] - T[l]) - l * (S[m] - S[l]) + r * (S[r] - S[m]) - (T[r] - T[m])

    dp = [0] * (N + 2)
    count = [0] * (N + 2)

    def solve(fee):  # (最小の費用, そのときの一番少ない個数)
        # (l, l が一番よい範囲の始まり)
        ls = [0]
        starts = [1]
        head = 0
        for r in range(1, N + 2):
            while head + 1 < len(ls) and starts[head + 1] <= r:
                head += 1
            l = ls[head]
            dp[r] = dp[l] + cost(l, r) + fee
            count[r] = count[l] + 1
            if r == N + 1:
                break
            # r を候補に加える
            while len(ls) > head:
                l = ls[-1]
                s = max(starts[-1], r + 1)
                a, b = dp[r] + cost(r, s), dp[l] + cost(l, s)
                if a < b or (a == b and count[r] < count[l]):
                    ls.pop()
                    starts.pop()
                else:
                    break
            if len(ls) <= head:
                ls.append(r)
                starts.append(r + 1)
            else:
                l = ls[-1]
                ok, ng = N + 2, max(starts[-1], r + 1)  # ok からは r の方がよい
                while ok - ng > 1:
                    s = (ok + ng) // 2
                    a, b = dp[r] + cost(r, s), dp[l] + cost(l, s)
                    if a < b or (a == b and count[r] < count[l]):
                        ok = s
                    else:
                        ng = s
                if ok <= N + 1:
                    ls.append(r)
                    starts.append(ok)
        # 番兵 N+1 の分の料金は除く
        return dp[N + 1] - fee, count[N + 1] - 1

    low, high = -1, N * 10**5 + 1  # high なら K 個以下
    while high - low > 1:
        fee = (low + high) // 2
        if solve(fee)[1] <= K:
            high = fee
        else:
            low = fee
    value, _ = solve(high)
    print(value - high * K)


main()
```

計算量：O(N log N × log(費用の最大))

## 間違えやすいところ

- 二分探索の判定では、費用が同じとき、いつも「個数が少ない方」を選ぶようにそろえます。

## 覚えておきたいこと

「ちょうど K 個」で、費用が凸なら、**1つごとの料金を二分探索**する（エイリアンDP）。

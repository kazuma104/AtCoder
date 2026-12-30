# ABC273 F - Hammer 2

[問題ページ](https://atcoder.jp/contests/abc273/tasks/abc273_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ける範囲を左右に広げる区間DP**

## 問題の要約

数直線の原点から X まで行きます。N 枚の壁があり、壁 i は、ハンマー i を拾った後でなければ通れません。最短の移動距離を求めてください（無理なら −1）。

- N ≤ 1500

## 考え方

今までに通った範囲は、いつも原点を含む**続いた区間** [l, r] です。しかも、最後にいるのは、区間を広げた直後なら、必ず左端か右端です。

原点から左にある点（壁、ハンマー、ゴール）を近い順に L_1, L_2, …、右にある点を R_1, R_2, … とします。

`dp[i][j][端]` = 左に i 個、右に j 個の点まで行き、今、左端（または右端）にいるときの、最短の距離

次は、左の i+1 個目か、右の j+1 個目へ広げます。それが壁なら、**ハンマーが今の区間の中にある**ときだけ通れます。

答えは、X を含む区間の全部の中の最小です。

状態は `1500 × 1500 × 2` くらいです。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1 10
4
-3
```

出力
```text
16
```

左へ3、右へ13 です。

## コード

```python
def main():
    N, X = map(int, input().split())
    Y = list(map(int, input().split()))
    Z = list(map(int, input().split()))
    hammer = dict(zip(Y, Z))  # 壁の場所 → ハンマーの場所
    points = Y + Z + [X]
    L = [0] + sorted((p for p in points if p < 0), reverse=True)
    R = [0] + sorted(p for p in points if p > 0)
    INF = 10**18
    goal_i = L.index(X) if X < 0 else INF
    goal_j = R.index(X) if X > 0 else INF
    n, m = len(L), len(R)
    need_r = [hammer.get(p, 0) for p in R]  # 0 なら、いつでも通れる
    best = INF
    old0, old1 = [INF] * m, [INF] * m  # 1 つ前の i の、左端・右端にいるとき
    for i in range(n):
        new0, new1 = [INF] * m, [INF] * m
        l = L[i]
        need = hammer.get(l, 0)
        for j in range(m):
            r = R[j]
            if i == 0 and j == 0:
                new0[0] = new1[0] = 0
            if i > 0 and L[i - 1] <= need <= r:  # 左へ広げる
                a = old0[j] + L[i - 1] - l
                b = old1[j] + r - l
                new0[j] = a if a < b else b
            if j > 0 and l <= need_r[j] <= R[j - 1]:  # 右へ広げる
                a = new1[j - 1] + r - R[j - 1]
                b = new0[j - 1] + r - l
                new1[j] = a if a < b else b
            if i >= goal_i or j >= goal_j:
                x = new0[j] if new0[j] < new1[j] else new1[j]
                if x < best:
                    best = x
        old0, old1 = new0, new1
    print(best if best < INF else -1)


main()
```

計算量：O(N²)

## 間違えやすいところ

- ハンマーが壁の向こう側にあって、反対側からも行けないなら、通れません。

## 覚えておきたいこと

数直線を動き回る問題は、通った範囲が**区間**になるので、「区間と、どちらの端にいるか」の DP。

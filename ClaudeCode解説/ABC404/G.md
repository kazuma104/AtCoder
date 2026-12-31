# ABC404 G - Specified Range Sums

[問題ページ](https://atcoder.jp/contests/abc404/tasks/abc404_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和の差の条件を、一番長い道に直す**

## 問題の要約

正の整数の列 A（長さ N）で、「L_i 番目から R_i 番目までの合計が S_i」という条件を M 個満たすもののうち、合計の最小を求めてください（なければ −1）。

- N, M ≤ 4000

## 考え方

累積和を `P_0 = 0, P_1, …, P_N` とします。条件は全部、P の差の条件です。

- A は正の整数：`P_i ≥ P_{i−1} + 1`
- 合計が S：`P_R ≥ P_{L−1} + S` かつ `P_{L−1} ≥ P_R − S`

「`P_v ≥ P_u + w`」を、辺 `u → v`（長さ w）と考えると、全部を満たす一番小さい P_N は、0 から N への**一番長い道**の長さです。

長さがプラスの輪があると、いくらでも長くなるので、条件を満たせません（−1）。

**ベルマン・フォード法**を使います。全部の辺で P を直すことをくり返し、変わらなくなったら終わりです。頂点の数（N + 1 回）より多くくり返しても変わり続けるなら、プラスの輪があります。

1回のくり返しは `N + 2M` 回なので、多くても 5000万回くらいです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 3
1 2 4
2 3 5
3 4 3
```

出力
```text
7
```

A = (1, 3, 2, 1) のとき、合計が最小の 7 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    conditions = [(data[i] - 1, data[i + 1], data[i + 2]) for i in range(2, 2 + 3 * M, 3)]
    P = list(range(N + 1))
    for _ in range(N + 2):
        changed = False
        for l, r, s in conditions:
            a, b = P[l], P[r]
            if b < a + s:
                P[r] = a + s
                changed = True
            elif a < b - s:
                P[l] = b - s
                changed = True
        for i in range(1, N + 1):
            if P[i] <= P[i - 1]:
                P[i] = P[i - 1] + 1
                changed = True
        if P[0] > 0:  # 0 にもどる、プラスの輪がある
            break
        if not changed:
            print(P[N])
            return
    print(-1)


main()
```

計算量：O(N (N + M))

## 間違えやすいところ

- 「合計が S」は、2つの向きの条件に分けます。

## 覚えておきたいこと

差の条件だけの問題は、**グラフの最長（最短）経路**。プラスの輪があれば、条件が矛盾している。

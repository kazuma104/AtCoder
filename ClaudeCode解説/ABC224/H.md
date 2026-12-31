# ABC224 H - Security Camera 2

[問題ページ](https://atcoder.jp/contests/abc224/tasks/abc224_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：反対側の問題（双対）を費用流で解く**

## 問題の要約

左に L 個、右に R 個の頂点があり、カメラを置きます。全部の (i, j) で「左 i と右 j のカメラの合計が C_ij 個以上」にする、最小の費用を求めてください。

- L, R ≤ 100、A_i, B_j ≤ 10、C_ij ≤ 100

## 考え方

### 反対側の問題に変える

「費用を最小にする」問題には、「利益を最大にする」という**裏返しの問題（双対問題）**があり、答えが同じになることが知られています。

この問題の裏返しは、次のようになります。

- 左 i から右 j へ、荷物を f_ij 個運ぶ。1個につき **C_ij 円の利益**
- 左 i から出せるのは **A_i 個**まで、右 j に入れられるのは **B_j 個**まで
- 利益の合計を最大にする

### 最小費用流

これは**最大費用流**の問題です。1個ずつ、今一番利益の大きい道を見つけて流し、利益がなくなったら終わります。前に流したものを戻すこともできる（逆向きの辺）ので、必ず最善になります。

道を見つけるには**ダイクストラ法**を使います。費用がマイナスになる分は、「ポテンシャル」を使って 0 以上に直します。流す量は合計 1000 以下なので、間に合います。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1 2
10
3 4
5 6
```

出力
```text
39
```

右に 5個と6個置くと 15+24 = 39 円です。左に置くと 1個10円なので、右だけが得です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    L, R = data[0], data[1]
    A = data[2:2 + L]
    B = data[2 + L:2 + L + R]
    C = [data[2 + L + R + i * R:2 + L + R + (i + 1) * R] for i in range(L)]
    flow = [[0] * R for _ in range(L)]
    INF = 10**9
    # ポテンシャル：費用 -C が、どの辺でも 0 以上になるように決める
    left = [0] * L
    right = [min(-C[i][j] for i in range(L)) for j in range(R)]
    goal = min(right)
    ans = 0
    while True:
        dist_l = [0 if A[i] > 0 else INF for i in range(L)]
        # 出発点から左への費用 0 を、ポテンシャルで直す
        dist_l = [d - left[i] if d == 0 else INF for i, d in enumerate(dist_l)]
        dist_r = [INF] * R
        by_l = [-1] * L  # 1 つ前の頂点
        by_r = [-1] * R
        done_l = [False] * L
        done_r = [False] * R
        while True:
            # まだ決まっていない中で、一番近い頂点
            best, v, side = INF, -1, 0
            for i in range(L):
                if not done_l[i] and dist_l[i] < best:
                    best, v, side = dist_l[i], i, 0
            for j in range(R):
                if not done_r[j] and dist_r[j] < best:
                    best, v, side = dist_r[j], j, 1
            if v < 0:
                break
            if side == 0:
                done_l[v] = True
                base = best + left[v]
                for j in range(R):
                    d = base - C[v][j] - right[j]
                    if d < dist_r[j]:
                        dist_r[j] = d
                        by_r[j] = v
            else:
                done_r[v] = True
                base = best + right[v]
                for i in range(L):
                    if flow[i][v] > 0:  # 流したものを戻す
                        d = base + C[i][v] - left[i]
                        if d < dist_l[i]:
                            dist_l[i] = d
                            by_l[i] = v
        # 本当の費用に直す
        for i in range(L):
            left[i] = min(INF, dist_l[i] + left[i])
        for j in range(R):
            right[j] = min(INF, dist_r[j] + right[j])
        goal, last = min((right[j], j) if B[j] > 0 else (INF, j) for j in range(R))
        if goal >= 0:  # もう利益が出ない
            break
        # 道に沿って、流せる量を調べる
        path = []
        amount = B[last]
        j = last
        while True:
            i = by_r[j]
            path.append((i, j, 1))
            if by_l[i] < 0:
                amount = min(amount, A[i])
                break
            j = by_l[i]
            path.append((i, j, -1))
            amount = min(amount, flow[i][j])
        A[i] -= amount
        B[last] -= amount
        for i, j, sign in path:
            flow[i][j] += sign * amount
        ans -= goal * amount
    print(ans)


main()
```

計算量：O(流す回数 × (L + R)²)

## 間違えやすいところ

- 右にだけ・左にだけ置くような単純な作戦では、最小になりません。

## 覚えておきたいこと

「どの組でも合計が○以上」の最小費用は、**双対にすると、運ぶ利益の最大化（費用流）**。

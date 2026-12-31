# ABC320 F - Fuel Round Trip

[問題ページ](https://atcoder.jp/contests/abc320/tasks/abc320_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行きと帰りの燃料を、同時に持つ**

## 問題の要約

座標 0 から X_N まで行って、もどってきます。燃料は最大 H リットルで、最初は満タンです。途中のガソリンスタンド i（P_i 円で F_i リットル）は、行きと帰りを合わせて1回だけ使えます。最小の金額を求めてください（無理なら −1）。

- N, H ≤ 300

## 考え方

同じスタンドを行きと帰りの両方で使えないので、行きだけを先に決めることができません。

そこで、**行きと帰りを同時に**、座標 0 から順に進めます。

`dp[a][b]` = 今の場所 X_i で、「行きに X_i を出るときの燃料が a」「帰りに X_i に着いたときの燃料が b」であるときの、最小の金額。

最初は、a = H で、b は何でもよい（0〜H、金額 0）です。

### 次の場所へ（距離 d）

- 行きの燃料は `a − d`（0 以上）
- 帰りは、次の場所を**出る**ときに `b + d` 必要（H 以下）

次の場所のスタンドについて、

- 使わない：そのまま
- 行きに使う：行きの燃料が `min(a + F, H)` になる
- 帰りに使う：帰りに着いたときの燃料を b' とすると、`min(b' + F, H)` が、出るときの燃料

の3通りを試します。

折り返しの X_N では、行きに着いた燃料と、帰りに出る燃料が同じなので、`dp[a][a]` の最小が答えです。numpy で、表をまとめてずらして計算します。

## 小さい例で確認

入力
```text
4 10
2 5 9 11
8 10
5 8
4 9
```

出力
```text
9
```

行きに座標9、帰りに座標5のスタンドを使って、4 + 5 = 9 円です。

## コード

```python
import sys
import numpy as np

data = list(map(int, sys.stdin.read().split()))
N, H = data[0], data[1]
X = [0] + data[2:2 + N]
stations = data[2 + N:]
INF = 10**12
dp = np.full((H + 1, H + 1), INF, dtype=np.int64)
dp[H, :] = 0
for i in range(1, N + 1):
    d = X[i] - X[i - 1]
    now = np.full((H + 1, H + 1), INF, dtype=np.int64)
    if d <= H:
        now[:H + 1 - d, d:] = dp[d:, :H + 1 - d]
    if i == N:
        best = int(np.diagonal(now).min())
        print(best if best < INF else -1)
        break
    p, f = stations[2 * i - 2], stations[2 * i - 1]
    dp = now.copy()  # 使わない
    # 行きに使う
    dp[f:H + 1] = np.minimum(dp[f:H + 1], now[:H + 1 - f] + p)
    dp[H] = np.minimum(dp[H], now[H - f:].min(axis=0) + p)
    # 帰りに使う
    dp[:, :H + 1 - f] = np.minimum(dp[:, :H + 1 - f], now[:, f:] + p)
    dp[:, H - f:] = np.minimum(dp[:, H - f:], now[:, H:] + p)
```

計算量：O(N H²)

## 間違えやすいところ

- 満タンをこえる分は捨てられるので、「あふれる場合」を別に計算します。

## 覚えておきたいこと

行きと帰りで同じものを使うかが関係するときは、**両方の状態を同時に**進める。

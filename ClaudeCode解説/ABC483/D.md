# ABC483 D - Glitchy Robot

[問題ページ](https://atcoder.jp/contests/abc483/tasks/abc483_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：符号を変えると、それより後が全部ずれる**

## 問題の要約

座標 0 のロボットが、数列 A の順に `x → x + A_i` と動きます。動かす前に、A の要素を 1 つまで選んで符号を逆にできます。ロボットが通る整数座標の個数の最大を求めてください。

- N ≤ 2×10^5

## 考え方

通る範囲は続いているので、個数は `（最大の座標） − （最小の座標） + 1` です。

i 回目の後の座標を P_i（P_0 = 0）とします。A_i の符号を逆にすると、

- P_0 〜 P_{i−1}：変わらない
- P_i 〜 P_N：全部 **2 A_i だけ小さく**なる

だから、「先頭からの最小・最大」と「後ろからの最小・最大」を先に求めておけば、i ごとに、

```
最大 = max（前の最大, 後ろの最大 − 2 A_i）
最小 = min（前の最小, 後ろの最小 − 2 A_i）
```

がすぐに計算できます。何も変えない場合も、候補に入れます。

## 小さい例で確認

入力
```text
3
3 -2 4
```

出力
```text
10
```

-2 を逆にすると 0 → 3 → 5 → 9 で、10 個です。

## コード

```python
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, A = data[0], data[1:]
P = [0]
for a in A:
    P.append(P[-1] + a)
low, high = P[:], P[:]  # 後ろからの最小と最大
for i in range(N - 1, -1, -1):
    low[i] = min(low[i], low[i + 1])
    high[i] = max(high[i], high[i + 1])
ans = high[0] - low[0]
x = y = 0  # 先頭からの最小と最大
for i in range(N):
    d = 2 * A[i]
    ans = max(ans, max(y, high[i + 1] - d) - min(x, low[i + 1] - d))
    x = min(x, P[i + 1])
    y = max(y, P[i + 1])
print(ans + 1)
```

計算量：O(N)

## 間違えやすいところ

- 出発点の 0 も、通った座標です。

## 覚えておきたいこと

途中を1つ変える問題は、**前からの値と後ろからの値**を用意して、つなぐ。

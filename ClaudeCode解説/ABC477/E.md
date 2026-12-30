# ABC477 E - Wheel Distance

[問題ページ](https://atcoder.jp/contests/abc477/tasks/abc477_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：中心を通るか、輪だけを通るか**

## 問題の要約

頂点 1〜N が輪につながり（重み A_i）、どの頂点も中心 N + 1 とつながっています（重み B_i）。Q 個の質問ごとに、2頂点の最短の距離を答えてください。

- N, Q ≤ 2×10^5

## 考え方

最短の道は、次のどちらかです。

- 中心を**通らない**：輪を右回りか左回りに進む。長さは、A の累積和で求まる
- 中心を**通る**：S から中心までの最短 + 中心から T までの最短

### 中心までの最短 D_i

直接行く B_i だけでなく、輪を少し進んでから中心へ行く方が短いこともあります。

```
D_i = min(B_i, D_{隣} + 隣までの重み)
```

右回りに 2 周、左回りに 2 周、この式で直していけば、正しい値になります（輪なので、1周では、後ろの方の値が前に伝わらない）。

T が中心のときは、D_S が答えです。

## 小さい例で確認

入力
```text
4 3
1 1 1 9
9 2 9 9
1 3
1 4
3 5
```

出力
```text
2
3
3
```

1 → 4 は、輪で 1 + 1 + 1 = 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    D = data[2 + N:2 + 2 * N]
    for i in range(2 * N):
        i %= N
        j = (i + 1) % N
        D[j] = min(D[j], D[i] + A[i])
    for i in range(2 * N, 0, -1):
        i %= N
        D[i - 1] = min(D[i - 1], D[i] + A[i - 1])
    P = [0]
    for a in A:
        P.append(P[-1] + a)
    out = []
    for q in range(2 + 2 * N, 2 + 2 * N + 2 * Q, 2):
        s, t = data[q] - 1, data[q + 1] - 1
        if t == N:
            out.append(D[s])
        else:
            x = P[t] - P[s]
            out.append(min(x, P[N] - x, D[s] + D[t]))
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 中心へは、直接行くのが最短とは限りません。

## 覚えておきたいこと

輪 + 中心のグラフは、**「中心までの最短」と「輪の累積和」**だけで答えられる。

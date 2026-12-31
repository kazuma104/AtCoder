# ABC233 Ex - Manhattan Christmas Tree

[問題ページ](https://atcoder.jp/contests/abc233/tasks/abc233_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：45度回して正方形の中を数える**

## 問題の要約

平面に N 個の点があります。質問ごとに、点 (a, b) からマンハッタン距離で K 番目に近い点までの距離を答えてください。

- N, Q ≤ 10^5、座標 ≤ 10^5

## 考え方

### 45度回す

`u = x + y`、`v = x − y` とすると、マンハッタン距離 d 以内の範囲は、u も v も ±d 以内の**正方形**になります。

### 二分探索

「距離 d 以内に K 個以上あるか」を考えて、d を二分探索します。そのためには、「長方形の中の点の個数」をすぐに数える必要があります。

### ウェーブレット行列

点を u の順に並べると、u の範囲は「続いた番号の範囲」になります。その中で「v がある値より小さいものの個数」を、**ウェーブレット行列**で数えます。

これは、v の2進数を上のビットから順に見て、「ビットが 0 のものを左、1 のものを右」と並べ直していく道具です。それぞれの段で、「先頭から何個が 0 か」を覚えておけば、範囲がどこへ移るかがすぐに分かります。

numpy を使い、**全部の質問をまとめて**二分探索します。

## 小さい例で確認

入力
```text
2
0 0
3 1
2
1 0 1
1 0 2
```

出力
```text
1
3
```

(1,0) からの距離は 1 と 3 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
points = data[1:1 + 2 * N].reshape(N, 2)
asks = data[2 + 2 * N:].reshape(-1, 3)
SHIFT = 10**5  # v を 0 以上にするため
BITS = 18

U = points[:, 0] + points[:, 1]
V = points[:, 0] - points[:, 1] + SHIFT
order = np.argsort(U, kind="stable")
U, V = U[order], V[order]

zeros = []  # 段ごとの、先頭から何個が 0 か
borders = []
now = V
for k in range(BITS - 1, -1, -1):
    bit = now >> k & 1
    zeros.append(np.concatenate([[0], np.cumsum(1 - bit)]))
    borders.append(int(zeros[-1][-1]))
    now = np.concatenate([now[bit == 0], now[bit == 1]])


def less(l, r, value):
    # 番号 l 〜 r-1 で、v が value より小さいものの個数
    value = np.clip(value, 0, (1 << BITS) - 1)
    result = np.zeros(len(l), dtype=np.int64)
    for i, k in enumerate(range(BITS - 1, -1, -1)):
        zl, zr = zeros[i][l], zeros[i][r]
        one = (value >> k & 1) == 1
        result += np.where(one, zr - zl, 0)
        l = np.where(one, borders[i] + l - zl, zl)
        r = np.where(one, borders[i] + r - zr, zr)
    return result


qu = asks[:, 0] + asks[:, 1]
qv = asks[:, 0] - asks[:, 1] + SHIFT
K = asks[:, 2]
ng = np.full(len(K), -1, dtype=np.int64)
ok = np.full(len(K), 2 * 10**5, dtype=np.int64)
for _ in range(18):
    d = (ok + ng) // 2
    l = np.searchsorted(U, qu - d, side="left")
    r = np.searchsorted(U, qu + d, side="right")
    count = less(l, r, qv + d + 1) - less(l, r, qv - d)
    enough = (count >= K) & (d >= 0)
    ok = np.where(enough, d, ok)
    ng = np.where(enough, ng, d)
print("\n".join(map(str, ok.tolist())))
```

計算量：O((N + Q) log²(座標))

## 間違えやすいところ

- v はマイナスになるので、全体に 10^5 を足しておきます。

## 覚えておきたいこと

マンハッタン距離は**45度回すと正方形**。範囲の中で「○より小さい個数」はウェーブレット行列。

# ABC260 G - Scalene Triangle Area

[問題ページ](https://atcoder.jp/contests/abc260/tasks/abc260_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：三角形のいもす法**

## 問題の要約

N×N のマスにコマがあります。(s, t) のコマは、`u ≥ s, v ≥ t, (u − s) + (v − t)/2 < M` のマス (u, v) を守ります。Q 個のマスについて、守っているコマの数を答えてください。

- N ≤ 2000、Q ≤ 2×10^5

## 考え方

### コマが守る形

s から k 行下では、`v − t < 2(M − k)` なので、列 t から `t + 2(M−k) − 1` までの範囲を守ります。下に行くほど、右端が2つずつ左に寄る**三角形**です。

### 行ごとのいもす法

1行の中で範囲に 1 を足すには、左端に +1、右端の次に −1 を置いて累積和をとります。

- +1 の場所：列 t。行が変わっても**同じ列**
- −1 の場所：列 t + 2(M−k)。1行下がると**2つ左**へ動く

だから、+1 の配列 `left` と、−1 の配列 `right` を持って、上の行から順に、

1. `right` を2つ左にずらす
2. この行のコマを、`left` の列 t と、`right` の列 t + 2M に足す
3. M 行上のコマは三角形が終わったので、`left` と `right` の両方から消す（このとき、右端はちょうど列 t に来ている）
4. `left − right` の累積和が、この行の答え

numpy を使えば、1行の処理は速いです。

## 小さい例で確認

入力
```text
4 2
OXXX
XXXX
XXOX
XXXX
3
1 4
2 2
4 4
```

出力
```text
1
1
1
```

(1,1) のコマは、1行目の4マスと、2行目の2マスを守ります。

## コード

```python
import sys
import numpy as np

data = sys.stdin.buffer.read().split()
N, M = int(data[0]), int(data[1])
S = [(np.frombuffer(s, dtype=np.uint8) == ord("O")).astype(np.int32) for s in data[2:2 + N]]
answer = np.zeros((N, N), dtype=np.int32)
left = np.zeros(N, dtype=np.int32)
right = np.zeros(N + 2 * M, dtype=np.int32)
for i in range(N):
    right[:-2] = right[2:].copy()  # 2 つ左にずらす
    right[-2:] = 0
    left += S[i]
    right[2 * M:] += S[i]
    if i >= M:  # 三角形が終わったコマ
        left -= S[i - M]
        right[:N] -= S[i - M]
    answer[i] = np.cumsum(left - right[:N])
queries = np.array(data[3 + N:], dtype=np.int64).reshape(-1, 2) - 1
print("\n".join(map(str, answer[queries[:, 0], queries[:, 1]].tolist())))
```

計算量：O(N(N + M) + Q)

## 間違えやすいところ

- 右端が盤の外にあっても、下の行で盤の中に入ってくるので、長い配列で覚えておきます。

## 覚えておきたいこと

斜めの形の範囲に足すときも、**端の +1 と −1 がどう動くか**を考えれば、いもす法が使える。

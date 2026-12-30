# ABC370 F - Cake Division

[問題ページ](https://atcoder.jp/contests/abc370/tasks/abc370_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二分探索の判定を、全部の始まりでまとめて行う**

## 問題の要約

輪になった N 個のピース（重さ A_i）を、K 人に連続する部分で分けます。重さの一番小さい人の重さを最大にします。その最大値 x と、どの最適な分け方でも切られない切れ目の個数を求めてください。

- N ≤ 2×10^5

## 考え方

### x を決めたときの判定

「全員が x 以上もらえるか」を調べます。始まりの切れ目 i を決めれば、「x 以上になるまで取って、次の人へ」を K 回くり返し、1周以内（`i + N` まで）で終わればできます。

輪は、数列を2つ並べて一直線にします。

### 全部の始まりを同時に

`next[i]` = i から始めて、合計が初めて x 以上になる場所は、累積和の二分探索で求まります。K 回進んだ場所は、**ダブリング**で求めます。numpy なら、全部の i をまとめて計算できます。

x が大きいほど難しくなるので、x を**二分探索**します。

### 切られない切れ目

最大の x について、「i から始めてできる」切れ目が、どれかの最適な分け方で切られる切れ目です（分け方の、どの切れ目を始まりにしてもよいため）。できない切れ目の個数が y です。

## 小さい例で確認

入力
```text
5 2
3 6 8 6 4
```

出力
```text
13 1
```

公式の例と同じです。

## コード

```python
import numpy as np

N, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
P = np.zeros(2 * N + 1, dtype=np.int64)
P[1:] = np.cumsum(np.concatenate([A, A]))
start = np.arange(N)


def good(x):  # 始まりにできる切れ目の個数
    step = np.append(np.searchsorted(P, P + x), 2 * N + 1)
    place = start
    k = K
    while k:
        if k & 1:
            place = step[place]
        k >>= 1
        if k:
            step = step[step]
    return int((place <= start + N).sum())


ok, ng = 0, int(P[N]) // K + 1
while ng - ok > 1:
    x = (ok + ng) // 2
    if good(x) > 0:
        ok = x
    else:
        ng = x
print(ok, N - good(ok))
```

計算量：O(N log N log(合計))

## 間違えやすいところ

- 1つの始まりだけで判定すると、輪の切り方によって失敗することがあります。

## 覚えておきたいこと

輪を分ける問題は、**2つ並べて一直線にし、全部の始まりをダブリングでまとめて**調べる。

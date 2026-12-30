# ABC441 F - Must Buy

[問題ページ](https://atcoder.jp/contests/abc441/tasks/abc441_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：その商品を使う最大と、使わない最大をくらべる**

## 問題の要約

N 個の商品に値段 P_i と価値 V_i があります。値段の合計が M 以下で価値の合計を最大にするとき、それぞれの商品が、A: 必ず選ぶ、B: 選んでも選ばなくてもよい、C: 決して選ばない、のどれかを答えてください。

- N ≤ 1000、M ≤ 5×10^4

## 考え方

商品 i ごとに、

- `使う` = i を必ず選ぶときの、価値の最大
- `使わない` = i を選ばないときの、価値の最大

を求めます。使う方が大きければ A、同じなら B、小さければ C です。

i を除いたナップサックを毎回計算すると、`N² M` 回になってしまいます。そこで、

- `pre[i][w]` = 最初の i 個だけの、値段 w 以下の最大
- `suf[i][w]` = i 番目より後だけの、値段 w 以下の最大

の2つを作っておけば、`max_w ( pre[i][w] + suf[i][残り − w] )` で求まります。1つの商品につき O(M) なので、全体で O(N M) です。

表は `1000 × 50000` 個の 64 ビットの整数で 400 MB になるので、`suf` だけを全部持ち、`pre` は1行だけ持って更新します。

## 小さい例で確認

入力
```text
3 5
2 4
3 6
2 4
```

出力
```text
BAB
```

商品 2 と、1 か 3 のどちらかで、価値 10 です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    P, V = data[2::2], data[3::2]

    def add(dp, p, v):  # 商品を1つ加えた表を作る
        new = dp.copy()
        np.maximum(new[p:], dp[:M + 1 - p] + v, out=new[p:])
        return new

    suf = [None] * (N + 1)
    suf[N] = np.zeros(M + 1, dtype=np.int64)
    for i in range(N - 1, 0, -1):
        suf[i] = add(suf[i + 1], P[i], V[i])
    pre = np.zeros(M + 1, dtype=np.int64)
    ans = []
    for i in range(N):
        after = suf[i + 1][::-1]  # after[w] = suf[M - w]
        without = int((pre + after).max())
        use = int((pre[:M + 1 - P[i]] + after[P[i]:]).max()) + V[i]
        ans.append("A" if use > without else "B" if use == without else "C")
        pre = add(pre, P[i], V[i])
        suf[i + 1] = None  # もう使わない
    print("".join(ans))


main()
```

計算量：O(N M)

## 間違えやすいところ

- 1つの最適な選び方だけを見ると、A と B を区別できません。

## 覚えておきたいこと

「1つだけ除いた」ナップサックは、**前からの表と後ろからの表**を合わせる。

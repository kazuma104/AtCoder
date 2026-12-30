# ABC485 F - Big Bridge

[問題ページ](https://atcoder.jp/contests/abc485/tasks/abc485_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：橋を渡るのを逆向きに見て、軽い品物から増やす**

## 問題の要約

N 個の商品（料金 c_i、価値 v_i）があります。橋を 1 回渡ると、1 以上の料金が全部 1 下がります。j = 0〜M のそれぞれで、橋を j 回渡った後、料金の合計を M 以下にして選ぶときの、価値の最大を求めてください。

- N ≤ 100、c_i ≤ M ≤ 10^4

## 考え方

j 回渡った後の料金は `max(c_i − j, 0)` です。j ごとにナップサックを計算すると、`N M × M` = 10^10 回で間に合いません。

### j を大きい方から見る

`j = M` では、全部の料金が 0 です。j を 1 ずつ**減らす**と、`c_i > j` の商品の料金が 1 ずつ増えていきます。

料金が 0 の商品は、全部もらえます。それ以外の商品について、

```
F[k][s] = 料金が 1 以上の商品を k 個、合計 s 以下で選ぶときの、価値の最大
```

を持ちます。

### j を減らすときの変化

j が d 減ると、k 個選んだときの合計は、ちょうど **k d 増えます**。だから、F[k] を k d だけ右へずらせばよいです。s が M をこえた部分は捨てます。

新しく料金が 1 以上になる商品は、料金がまだ 0 の瞬間（j = c_i）に加えます。そのときは `F[k+1][s] = max(F[k+1][s], F[k][s] + v)` だけです。

ずらす計算は、商品が増えるときだけまとめて行います。その間の j の答えは、`F[k][M − k d]` の最大なので、numpy で k ごとにまとめて取り出せます。

全部で O(N² M) です。

## 小さい例で確認

入力
```text
2 3
3 5
2 4
```

出力
```text
5
9
9
9
```

j = 0 では 3 + 2 = 5 > 3 なので片方だけ、j = 1 では 2 + 1 = 3 で両方です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    goods = sorted(zip(data[2::2], data[3::2]), reverse=True)
    MINUS = -(1 << 60)
    F = np.full((N + 1, M + 1), MINUS, dtype=np.int64)
    F[0] = 0
    free = sum(v for c, v in goods)
    ans = [0] * (M + 1)
    now = M  # F は j = now のときのもの
    for n, (c, v) in enumerate(goods + [(0, 0)]):  # 料金がある商品は n 個
        # j = now, now-1, ..., c+1 に答える（c は次の商品の料金。最後だけ 0 まで）
        last = c + 1 if n < N else 0
        count = now - last + 1
        if count > 0:
            best = np.zeros(count, dtype=np.int64)
            for k in range(1, n + 1):
                row = F[k, M::-k][:count]
                np.maximum(best[:len(row)], row, out=best[:len(row)])
            for d in range(count):
                ans[now - d] = free + int(best[d])
        if n == N:
            break
        d = now - c
        if d:
            for k in range(1, n + 1):
                z = min(k * d, M + 1)
                F[k, z:] = F[k, :M + 1 - z].copy()
                F[k, :z] = MINUS
        for k in range(n, -1, -1):
            np.maximum(F[k + 1], F[k] + v, out=F[k + 1])
        free -= v
        now = c
        # j = c では、この商品の料金は 0 なので、次の答えでも正しい
    print("\n".join(map(str, ans)))


main()
```

計算量：O(N² M)

## 間違えやすいところ

- 選んだ個数 k を持たないと、「1回渡ると合計がいくつ変わるか」が分かりません。

## 覚えておきたいこと

「全員の値が同時に 1 変わる」ナップサックは、**選んだ個数を状態に入れ、表をずらす**。

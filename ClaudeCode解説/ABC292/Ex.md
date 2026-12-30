# ABC292 Ex - Rating Estimator

[問題ページ](https://atcoder.jp/contests/abc292/tasks/abc292_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平均が B 以上になる最初の場所を、木の上で探す**

## 問題の要約

N 回のコンテストに出ます。n 回目の後のレーティングは、1〜n 回目のパフォーマンスの平均です。ただし、一度 B 以上になると、その後は変わりません。「c 回目のパフォーマンスを x に変える」たびに、最後のレーティングを答えてください。

- N ≤ 5×10^5、Q ≤ 10^5

## 考え方

### B を引いておく

`平均 ≥ B` は、`Σ (P_i − B) ≥ 0` と同じです。だから、`d_i = P_i − B` として、**先頭からの合計が初めて 0 以上になる場所**を探す問題になります。

### セグメント木

区間ごとに、次の2つを持ちます。

- 合計
- 「区間の先頭からの合計」の最大値

2つの区間（左・右）を合わせるとき、最大値は `max(左の最大, 左の合計 + 右の最大)` です。

1つの値の変更は O(log N) です。

### 探す

木の根から下りていきます。「今までの合計 + 左の最大」が 0 以上なら、答えは左の中にあるので左へ、そうでなければ、左の合計を足して右へ進みます。

見つかったら `B + 合計 ÷ 場所`、なければ `B + 全部の合計 ÷ N` が答えです。

## 小さい例で確認

入力
```text
3 6 2
4 5 9
1 8
1 3
```

出力
```text
8
5.666666666666667
```

1つ目は1回目で 8 ≥ 6 なので 8 のままです。2つ目は一度も 6 以上にならず、(3 + 5 + 9) ÷ 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, B, Q = data[:3]
    size = 1
    while size < N:
        size *= 2
    total = [0] * (2 * size)
    best = [-(10**18)] * (2 * size)  # 先頭からの合計の最大
    for i in range(N):
        total[size + i] = best[size + i] = data[3 + i] - B
    for v in range(size - 1, 0, -1):
        a = 2 * v
        total[v] = total[a] + total[a + 1]
        best[v] = max(best[a], total[a] + best[a + 1])
    out = []
    pos = 3 + N
    for _ in range(Q):
        v = size + data[pos] - 1
        total[v] = best[v] = data[pos + 1] - B
        pos += 2
        v >>= 1
        while v:
            a = 2 * v
            t = total[a]
            total[v] = t + total[a + 1]
            x = t + best[a + 1]
            y = best[a]
            best[v] = x if x > y else y
            v >>= 1
        if best[1] < 0:
            out.append(B + total[1] / N)
            continue
        v = 1
        s = 0
        while v < size:
            v *= 2
            if s + best[v] < 0:  # 左にはない
                s += total[v]
                v += 1
        s += total[v]
        out.append(B + s / (v - size + 1))
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 使っていない葉の「最大」は、とても小さい数にしておきます。

## 覚えておきたいこと

「先頭からの合計が初めて条件を満たす場所」は、**合計と最大を持つセグメント木**の上で探す。

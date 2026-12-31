# ABC426 G - Range Knapsack Query

[問題ページ](https://atcoder.jp/contests/abc426/tasks/abc426_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中で分けて、左右のナップサックを合わせる**

## 問題の要約

N 個のアイテムに重みと価値があります。Q 回、「L〜R 番目のアイテムから、重みの合計が C 以下になるように選ぶときの、価値の最大」を答えてください。

- N ≤ 2×10^4、Q ≤ 2×10^5、W, C ≤ 500

## 考え方

質問ごとにナップサックを解くと、間に合いません。質問を先に全部読み、**分割統治**をします。

範囲 [a, b) を真ん中 m で分けます。L < m ≤ R の質問は、

- `left[i]` = i 〜 m−1 番目だけのナップサックの表（m から左へ、1つずつ加える）
- `right[i]` = m 〜 i 番目だけのナップサックの表（m から右へ）

の2つの表を合わせれば答えられます。重みを c と C − c に分けて、

```
max_c ( left[L][c] + right[R][C − c] )
```

501 通りを試すだけです。真ん中をまたがない質問は、左半分か右半分で、同じことをします。

表を作るのに `N × 15 段 × 500` = 1億5千万回、質問に `Q × 500` = 1億回です。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
2 3
1 2
3 5
3
1 3 3
1 2 3
2 2 5
```

出力
```text
5
5
2
```

1つ目は、アイテム 1 と 2（重さ 3、価値 5）か、アイテム 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    W, V = data[1:1 + 2 * N:2], data[2:1 + 2 * N:2]
    Q = data[1 + 2 * N]
    p = 2 + 2 * N
    X = 501
    table = [0] * (N * X)
    ans = [0] * Q

    def extend(old, new, i):  # 表 old にアイテム i を加えて、表 new を作る（old < 0 は空の表）
        w, v = W[i], V[i]
        if old < 0:
            for c in range(new, new + w):
                table[c] = 0
            for c in range(new + w, new + X):
                table[c] = v
            return
        d = new - old
        for c in range(old, old + w):
            table[c + d] = table[c]
        for c in range(old + w, old + X):
            a, b = table[c], table[c - w] + v
            table[c + d] = a if a > b else b

    stack = [(0, N, list(range(Q)))]
    while stack:
        a, b, queries = stack.pop()
        if not queries:
            continue
        if b - a == 1:
            for q in queries:
                if data[p + 3 * q + 2] >= W[a]:
                    ans[q] = V[a]
            continue
        m = (a + b) // 2
        small, big, cross = [], [], []
        for q in queries:
            l, r = data[p + 3 * q] - 1, data[p + 3 * q + 1]
            if r <= m:
                small.append(q)
            elif l >= m:
                big.append(q)
            else:
                cross.append(q)
        stack.append((a, m, small))
        stack.append((m, b, big))
        if not cross:
            continue
        extend(-1, (m - 1) * X, m - 1)
        for i in range(m - 2, a - 1, -1):
            extend((i + 1) * X, i * X, i)
        extend(-1, m * X, m)
        for i in range(m + 1, b):
            extend((i - 1) * X, i * X, i)
        for q in cross:
            C = data[p + 3 * q + 2]
            x = (data[p + 3 * q] - 1) * X
            y = (data[p + 3 * q + 1] - 1) * X + C
            best = 0
            for c in range(C + 1):
                s = table[x + c] + table[y - c]
                if s > best:
                    best = s
            ans[q] = best
    print("\n".join(map(str, ans)))


main()
```

計算量：O((N log N + Q) × C)

## 間違えやすいところ

- 表は「重さ c 以下」の最大なので、c を合計が C になるように分ければ十分です。

## 覚えておきたいこと

区間の質問で、引き算ができないものは、**真ん中で分けて、左右の結果を合わせる**（オフラインの分割統治）。

# ABC447 F - Centipede Graph

[問題ページ](https://atcoder.jp/contests/abc447/tasks/abc447_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次数で条件を言いかえて、木の直径のように求める**

## 問題の要約

「長さ k のムカデグラフ」は、k 個の頂点の道の、それぞれの頂点に、足（葉）を2つずつ付けたものです。木 T の中に、部分グラフとして入っているムカデグラフの、最大の長さを求めてください（N の合計は 2×10^5 以下）。

## 考え方

ムカデの体になる道の頂点は、隣の体のほかに、足にする頂点が2つ必要です。だから、つながっている辺の数（次数）は、

- 道の途中の頂点：2 + 2 = **4 以上**
- 道のはしの頂点：1 + 2 = **3 以上**
- 長さ 1（体が1つだけ）：2 以上

であればよいです。木なので、足が別の体や足と重なることはありません。N ≥ 3 の木には次数 2 以上の頂点が必ずあるので、答えは 1 以上です。

あとは、「はしは次数 3 以上、途中は次数 4 以上」の一番長い道を求めます。木の直径と同じように、葉の方から DP します。

`down[v]` = v から下へのびる体の、最大の長さ（v は途中かはし）

- 次数 4 以上：`1 + （子の down の最大）`
- 次数 3：1（はしにしかなれない）
- 次数 2 以下：0

v が道の一番上のとき、次数 4 以上なら `1 + （子の1番目）+（2番目）`、次数 3 なら `1 + （子の1番目）` が候補です。

## 小さい例で確認

入力
```text
1
9
1 2
1 3
1 4
4 5
4 6
4 7
7 8
7 9
```

出力
```text
3
```

頂点 1（次数 3）、4（次数 4）、7（次数 3）です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        graph = [[] for _ in range(N + 1)]
        for i in range(p + 1, p + 2 * N - 1, 2):
            a, b = data[i], data[i + 1]
            graph[a].append(b)
            graph[b].append(a)
        p += 2 * N - 1
        parent = [0] * (N + 1)
        order = [1]
        for v in order:
            for u in graph[v]:
                if u != parent[v]:
                    parent[u] = v
                    order.append(u)
        first = [0] * (N + 1)  # 子の down の 1 番目
        second = [0] * (N + 1)
        ans = 1
        for v in reversed(order):
            d = len(graph[v])
            if d <= 2:
                continue
            if d == 3:
                down = 1
                ans = max(ans, 1 + first[v])
            else:
                down = 1 + first[v]
                ans = max(ans, 1 + first[v] + second[v])
            q = parent[v]
            if down > first[q]:
                first[q], second[q] = down, first[q]
            elif down > second[q]:
                second[q] = down
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N)

## 間違えやすいところ

- はしの頂点は次数 3 でもよいですが、途中には使えません。

## 覚えておきたいこと

「部分グラフとして入っているか」は、木なら**次数の条件**に直せることがある。あとは木の直径の DP。

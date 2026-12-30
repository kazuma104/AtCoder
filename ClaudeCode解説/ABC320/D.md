# ABC320 D - Relative Position

[問題ページ](https://atcoder.jp/contests/abc320/tasks/abc320_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：分かった人から、位置を広げる**

## 問題の要約

人 1 が原点にいます。「A_i から見て B_i は (X_i, Y_i) だけ離れている」という情報が M 個あります。それぞれの人の位置を求めてください（決まらなければ undecidable）。

- N, M ≤ 2×10^5

## 考え方

人を頂点、情報を辺としたグラフを考えます。

- A の位置が分かれば、`B = A + (X, Y)`
- B の位置が分かれば、`A = B − (X, Y)`

なので、辺はどちらの向きにもたどれます。逆向きの辺には、マイナスの差を付けておきます。

人 1 から**幅優先探索**をして、着いた人の位置を順に決めます。着けなかった人は、位置が決まりません。情報は矛盾しないので、どの道で着いても同じ位置になります。

## 小さい例で確認

入力
```text
3 2
1 2 2 1
1 3 -1 -2
```

出力
```text
0 0
2 1
-1 -2
```

どちらも人1から直接分かります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 4 * M, 4):
        a, b, x, y = data[i:i + 4]
        graph[a].append((b, x, y))
        graph[b].append((a, -x, -y))
    place = [None] * (N + 1)
    place[1] = (0, 0)
    queue = [1]
    for v in queue:
        s, t = place[v]
        for u, x, y in graph[v]:
            if place[u] is None:
                place[u] = (s + x, t + y)
                queue.append(u)
    for p in place[1:]:
        print("undecidable" if p is None else f"{p[0]} {p[1]}")


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 逆向きの辺では、差の符号を反対にします。

## 覚えておきたいこと

「相対的な位置」の情報は、**両方向の辺**にして探索する。

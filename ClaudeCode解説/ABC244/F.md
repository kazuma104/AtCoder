# ABC244 F - Shortest Good Path

[問題ページ](https://atcoder.jp/contests/abc244/tasks/abc244_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：偶奇の集合と今の頂点でBFS**

## 問題の要約

グラフの上の道について、「頂点 i が出てくる回数の偶奇が s_i と同じ」となる最短の道の長さを、0/1 の文字列 S（2^N 通り）の全部について求め、合計してください。

- N ≤ 17

## 考え方

道の状態を「(頂点ごとの回数の偶奇の集合, 今いる頂点)」とします。状態は `2^17 × 17` = 約220万個です。

1歩進んで頂点 v に着くと、集合の v のビットが反転します。最短の長さを求めるので、**幅優先探索（BFS）**です。

- 始まり：長さ1の道。頂点 v だけの集合で、v にいる
- 進み方：隣の頂点 w へ。集合は `S XOR (1 << w)`

集合 S ごとに、BFS で**初めて出てきたときの長さ**が答えです。空の集合は長さ 0 です。

状態が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 1
1 2
```

出力
```text
4
```

00 → 0、10 → 1、01 → 1、11 → 2 で合計 4 です。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    graph = [[] for _ in range(N)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    # 状態の番号は 集合 * N + 今の頂点
    seen = bytearray((1 << N) * N)
    answer = [-1] * (1 << N)
    answer[0] = 0
    now = []
    for v in range(N):
        seen[(1 << v) * N + v] = 1
        now.append((1 << v) * N + v)
    length = 0
    while now:
        length += 1
        following = []
        for state in now:
            s, v = divmod(state, N)
            if answer[s] < 0:
                answer[s] = length
            for w in graph[v]:
                to = (s ^ (1 << w)) * N + w
                if not seen[to]:
                    seen[to] = 1
                    following.append(to)
        now = following
    print(sum(answer))


main()
```

計算量：O(2^N × (N + M))

## 間違えやすいところ

- 空の道（長さ 0）は、集合が空のときの答えです。

## 覚えておきたいこと

「回数の偶奇」は**集合（ビット）**で表し、今いる場所と合わせて BFS。

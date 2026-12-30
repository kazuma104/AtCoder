# ABC260 F - Find 4-cycle

[問題ページ](https://atcoder.jp/contests/abc260/tasks/abc260_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：鳩の巣原理で、途中で必ず見つかる**

## 問題の要約

左側に S 個、右側に T 個の頂点がある二部グラフから、4つの頂点の輪を1つ見つけてください（なければ −1）。

- S ≤ 3×10^5、T ≤ 3000、M ≤ 3×10^5

## 考え方

4つの頂点の輪は、「左の2頂点 u, u' が、右の2頂点 a, b の**両方**とつながっている」形です。

左の頂点 u を順に見て、u につながる右の頂点の組 (a, b) を全部調べ、表 `table[a][b]` に u を書きます。もう書いてあれば、その頂点と u で輪ができます。

### なぜ間に合うか

右の組 (a, b) は `T × (T−1) ÷ 2` = 約450万通りしかありません。輪が見つからない間は、毎回**新しい組**に書いているので、多くても450万回で終わります（**鳩の巣原理**）。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 3 5
1 3
1 4
1 5
2 4
2 5
```

出力
```text
1 2 4 5
```

4 と 5 の両方に、1 と 2 がつながっています。

## コード

```python
import sys
from array import array


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    S, T, M = data[:3]
    graph = [[] for _ in range(S + 1)]
    for i in range(3, 3 + 2 * M, 2):
        graph[data[i]].append(data[i + 1] - S - 1)
    table = array("i", [0]) * (T * T)
    for u in range(1, S + 1):
        near = sorted(graph[u])
        for i in range(len(near)):
            line = near[i] * T
            for j in range(i + 1, len(near)):
                k = line + near[j]
                if table[k]:
                    print(table[k], u, near[i] + S + 1, near[j] + S + 1)
                    return
                table[k] = u
    print(-1)


main()
```

計算量：O(T² + M)

## 間違えやすいところ

- (a, b) と (b, a) を同じ組にするため、小さい順にそろえます。

## 覚えておきたいこと

「新しいものしか出てこない間だけ続く」なら、**種類の数が計算量の上限**になる。

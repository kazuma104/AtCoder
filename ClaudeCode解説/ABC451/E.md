# ABC451 E - Tree Distance

[問題ページ](https://atcoder.jp/contests/abc451/tasks/abc451_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：候補の木は1つだけ。作って確かめる**

## 問題の要約

全部の2頂点の距離 A_{i,j} が与えられます。この距離になる木（辺の重みは自由）があるかどうかを判定してください。

- N ≤ 3000

## 考え方

もし木があるなら、その木は、「i と j の間に重み A_{i,j} の辺がある完全グラフ」の**最小全域木**です（木にない組の距離は、道の途中のどの辺よりも長いから）。

だから、最小全域木を1つ作り、その木での距離が、全部 A と同じかどうかを確かめればよいです。

### 作り方と確かめ方

**プリム法**を使います。頂点 0 から始め、木に一番近い頂点を1つずつ加えます。

新しい頂点 v が、木の頂点 p に重み w でつながったとき、もう木にある頂点 u との距離は `（u と p の距離） + w` です。これが A と同じかを、加えるたびに確かめます。途中まで正しければ、「u と p の距離」は `A[p][u]` そのものです。

1頂点につき O(N) の計算を、numpy でまとめて行います。

## 小さい例で確認

入力
```text
3
3 5
2
```

出力
```text
Yes
```

1 -3- 2 -2- 3 です。

## コード

```python
import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    A = np.zeros((N, N), dtype=np.int64)
    p = 1
    for i in range(N - 1):
        k = N - 1 - i
        A[i, i + 1:] = A[i + 1:, i] = data[p:p + k]
        p += k
    INF = 10**9
    near = A[0].copy()  # 木までの一番近い距離
    near[0] = INF
    parent = np.zeros(N, dtype=np.int64)
    inside = np.zeros(N, dtype=bool)
    inside[0] = True
    for _ in range(N - 1):
        v = int(np.argmin(near))
        q = int(parent[v])
        if (A[v][inside] != (A[q] + near[v])[inside]).any():
            print("No")
            return
        inside[v] = True
        closer = A[v] < near
        closer &= ~inside
        near[closer] = A[v][closer]
        parent[closer] = v
        near[v] = INF
    print("Yes")


main()
```

計算量：O(N²)

## 間違えやすいところ

- 辺の重みは 1 以上です。0 の辺がある木は考えなくてよいです。

## 覚えておきたいこと

「この距離になる木があるか」は、**最小全域木が唯一の候補**。作ってから確かめる。

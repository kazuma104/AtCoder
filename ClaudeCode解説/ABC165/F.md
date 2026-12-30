# ABC165 F - LIS on Tree

[問題ページ](https://atcoder.jp/contests/abc165/tasks/abc165_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：木の上のLIS（元に戻す）**

## 問題の要約

頂点に数の書かれた木があります。それぞれの頂点 k について、頂点 1 から k までの道に並ぶ数の、最長増加部分列の長さを求めてください。

- N ≤ 2×10^5

## 考え方

### 普通の列の場合

最長増加部分列（LIS）は、次の配列で求まります。

`last[j]` = 「長さ j+1 の増加列の、最後の数の最小値」

新しい数 a は、`last` の中で a 以上の最初の場所に、二分探索で入れ替えます。配列の長さが LIS の長さです。

### 木の場合

頂点 1 から深さ優先で進み、頂点に来るたびに同じ更新をします。**戻るときに、更新を元に戻します**。変わるのは1か所だけなので、「場所」と「前の値」を覚えておけば、すぐに戻せます。

## 小さい例で確認

入力
```text
4
1 3 2 4
1 2
1 3
3 4
```

出力
```text
1
2
2
3
```

頂点4までは 1, 2, 4 で長さ3です。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

N = int(input())
A = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

last = []
ans = [0] * (N + 1)
stack = [(1, 0, -1, 0)]  # (頂点, 親, 戻す場所, 戻す値)
while stack:
    v, parent, place, value = stack.pop()
    if place >= 0:  # 戻るとき
        if value == 0:
            last.pop()
        else:
            last[place] = value
        continue
    i = bisect_left(last, A[v])
    if i == len(last):
        last.append(A[v])
        stack.append((v, parent, i, 0))  # 0 は「増やした」印
    else:
        stack.append((v, parent, i, last[i]))
        last[i] = A[v]
    ans[v] = len(last)
    for u in graph[v]:
        if u != parent:
            stack.append((u, v, -1, 0))
print("\n".join(map(str, ans[1:])))
```

計算量：O(N log N)

## 間違えやすいところ

- 頂点ごとに配列をコピーすると、O(N²) になります。

## 覚えておきたいこと

木の上で列の問題を解くには、**進むときに更新し、戻るときに元に戻す**。

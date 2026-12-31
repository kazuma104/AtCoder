# ABC435 D - Reachability Query 2

[問題ページ](https://atcoder.jp/contests/abc435/tasks/abc435_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：矢印を逆にして、黒い頂点から広げる**

## 問題の要約

有向グラフの頂点は、最初は全部白です。「頂点 v を黒くする」「v から矢印をたどって、黒い頂点に着けるか答える」を Q 回行ってください。

- N, M, Q ≤ 3×10^5

## 考え方

「v から黒い頂点に着ける」は、矢印を全部**逆向き**にすると、「黒い頂点から v に着ける」と同じです。

そこで、v を黒くするときに、逆向きの矢印で、v から着ける頂点に全部しるしを付けます。もうしるしのある頂点からは、先へ進む必要がありません（その先にも、もうしるしがある）。

どの頂点も1回しか進まないので、全体で O(N + M) です。質問は、しるしを見るだけです。

## 小さい例で確認

入力
```text
4 3
1 2
2 3
4 3
4
2 1
1 2
2 1
2 4
```

出力
```text
No
Yes
No
```

2 を黒くすると、1 と 2 にしるしが付きます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    back = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 2 * M, 2):
        back[data[i + 1]].append(data[i])
    ok = [False] * (N + 1)
    out = []
    for i in range(3 + 2 * M, 3 + 2 * M + 2 * data[2 + 2 * M], 2):
        v = data[i + 1]
        if data[i] == 2:
            out.append("Yes" if ok[v] else "No")
        elif not ok[v]:
            ok[v] = True
            stack = [v]
            while stack:
                x = stack.pop()
                for y in back[x]:
                    if not ok[y]:
                        ok[y] = True
                        stack.append(y)
    print("\n".join(out))


main()
```

計算量：O(N + M + Q)

## 間違えやすいところ

- 質問のたびに探索すると、間に合いません。

## 覚えておきたいこと

「どこかの目的地に着けるか」は、**矢印を逆にして、目的地から広げる**。

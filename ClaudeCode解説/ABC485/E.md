# ABC485 E - Colorful Route

[問題ページ](https://atcoder.jp/contests/abc485/tasks/abc485_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：どの頂点も、違う色で2回来れば十分**

## 問題の要約

N 個の都市と、色のついた M 本の一方通行の道路があります。同じ色の道路を続けて通らずに、都市 1 から N へ行くとき、通る道路の本数の最小を求めてください（行けなければ −1）。

- N, M ≤ 2×10^5

## 考え方

**幅優先探索**で、短い順に調べます。状態は「今の都市」と「最後に通った色」です。

そのままでは、状態と道路の組が多すぎます。しかし、ある都市 v に来るとき、大事なのは**最初の 2 種類の色**だけです。

- 1回目（色 c で来た）：色 c 以外の道路を、全部使える
- 2回目（色 c' ≠ c で来た）：残りの、色 c の道路も使える
- 3回目より後：もう全部の道路が、もっと早く使われているので、いらない

だから、都市ごとに「まだ使っていない道路」のリストを持ち、来るたびに、使える道路を使って、リストから取り除きます。どの道路も 2 回までしか見ないので、全部で O(N + M) です。

## 小さい例で確認

入力
```text
4 4
1 2 1
2 4 1
2 3 2
3 4 1
```

出力
```text
3
```

1 → 2 → 4 は、同じ色が続くのでだめです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    roads = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 3 * M, 3):
        roads[data[i]].append((data[i + 1], data[i + 2]))
    first = [-1] * (N + 1)
    second = [-1] * (N + 1)
    first[1] = 0
    queue = [(1, 0, 0)]  # 都市、最後の色、本数
    for v, c, d in queue:
        if v == N:
            print(d)
            return
        rest = []
        for u, x in roads[v]:
            if x == c:
                rest.append((u, x))
            elif first[u] < 0:
                first[u] = x
                queue.append((u, x, d + 1))
            elif first[u] != x and second[u] < 0:
                second[u] = x
                queue.append((u, x, d + 1))
        roads[v] = rest
    print(-1)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 都市ごとに1回だけ調べると、使えない色で早く着いた場合に間違えます。

## 覚えておきたいこと

「直前と違う」という条件では、**上位 2 種類**を持てば足りる。

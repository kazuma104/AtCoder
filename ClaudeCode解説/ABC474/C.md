# ABC474 C - Remove and Append

[問題ページ](https://atcoder.jp/contests/abc474/tasks/abc474_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後に動かした順に、後ろに並ぶ**

## 問題の要約

順列 P に、「値が a である要素を、末尾に移す」を Q 回行った後の P を求めてください。

- N, Q ≤ 2×10^5

## 考え方

一度でも動かした値は、最後には後ろの方に集まります。その順番は、**最後に動かした時刻の順**です。動かしていない値は、もとの順のまま、前に残ります。

操作を**後ろから**見て、初めて出てきた値を順に集めると、「最後に動かした時刻の、遅い順」になります。これを逆にすれば、後ろに並ぶ部分です。

## 小さい例で確認

入力
```text
4 3
1 2 3 4
2
1
2
```

出力
```text
3 4 1 2
```

2 は 3 回目、1 は 2 回目が最後です。

## コード

```python
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
P = data[2:2 + N]
moved = [False] * (N + 1)
tail = []
for a in reversed(data[2 + N:]):
    if not moved[a]:
        moved[a] = True
        tail.append(a)
print(*[p for p in P if not moved[p]], *reversed(tail))
```

計算量：O(N + Q)

## 間違えやすいところ

- リストから本当に消して足すと、1回に O(N) かかります。

## 覚えておきたいこと

「末尾へ移す」のくり返しは、**最後の1回だけ**が大切。後ろから見る。

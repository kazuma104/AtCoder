# ABC315 E - Prerequisites

[問題ページ](https://atcoder.jp/contests/abc315/tasks/abc315_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：必要な本をたどって、下から並べる**

## 問題の要約

N 冊の本に、「先に読まなければならない本」があります。本 1 を読むために必要な本だけを、読む順に答えてください。

- N ≤ 2×10^5

## 考え方

本 1 から、「先に読む本」を順にたどると、必要な本が全部見つかります。

順番は、**深さ優先探索**の「帰りがけ」の順にすればよいです。つまり、「ある本に必要な本を全部読み終えてから、その本をリストに加える」とします。

再帰が深くなるので、スタックを使って書きます。頂点を2回積み、2回目に取り出したときに、リストへ加えます。

## 小さい例で確認

入力
```text
6
3 2 3 4
2 3 5
0
1 5
0
0
```

出力
```text
5 4 3 2
```

本 1 には 2, 3, 4 が必要で、2 には 3 と 5、4 には 5 が必要です。「5 3 4 2」などでも正解です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    need = [[]]
    pos = 1
    for _ in range(N):
        c = data[pos]
        need.append(data[pos + 1:pos + 1 + c])
        pos += 1 + c
    seen = [False] * (N + 1)
    order = []
    stack = [1]
    while stack:
        v = stack.pop()
        if v < 0:  # 必要な本を全部読み終えた
            order.append(-v)
        elif not seen[v]:
            seen[v] = True
            stack.append(-v)
            for u in need[v]:
                if not seen[u]:
                    stack.append(u)
    print(*order[:-1])  # 最後は本 1 自身


main()
```

計算量：O(N + C の合計)

## 間違えやすいところ

- 幅優先探索の逆順では、正しい順番にならないことがあります。

## 覚えておきたいこと

「先に必要なもの」の順番は、**深さ優先探索の帰りがけ順**。

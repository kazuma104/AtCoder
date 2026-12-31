# ABC424 C - New Skill Acquired

[問題ページ](https://atcoder.jp/contests/abc424/tasks/abc424_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：習得したスキルから、次に習得できるスキルへ**

## 問題の要約

スキル i は、(A_i, B_i) = (0, 0) なら最初から習得済み、そうでなければ、A_i か B_i の少なくとも一方を習得すれば習得できます。最後に習得できるスキルの個数を求めてください。

- N ≤ 2×10^5

## 考え方

矢印 `A_i → i` と `B_i → i` を引きます。「どちらか一方」でよいので、矢印をたどって行けるスキルは、全部習得できます。

最初から習得済みのスキルを全部出発点にして、**幅優先探索**で、行ける頂点を数えればよいです。

## 小さい例で確認

入力
```text
5
0 0
1 3
2 5
4 4
1 4
```

出力
```text
4
```

1 → 2 → 3、1 → 5 で、4 だけが習得できません。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
after = [[] for _ in range(N + 1)]
seen = [False] * (N + 1)
queue = []
for i in range(1, N + 1):
    a, b = map(int, input().split())
    if a == 0:
        seen[i] = True
        queue.append(i)
    else:
        after[a].append(i)
        after[b].append(i)
for v in queue:
    for u in after[v]:
        if not seen[u]:
            seen[u] = True
            queue.append(u)
print(len(queue))
```

計算量：O(N)

## 間違えやすいところ

- スキルの番号の順に1回見るだけでは、後の番号から習得できるものを見落とします。

## 覚えておきたいこと

「どれか1つあれば手に入る」は、**矢印をたどる幅優先探索**。

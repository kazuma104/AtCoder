# ABC218 E - Destruction

[問題ページ](https://atcoder.jp/contests/abc218/tasks/abc218_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残す辺を選ぶ**

## 問題の要約

つながったグラフから辺を取り除きます。辺 i を取り除くと C_i の報酬（マイナスなら罰金）です。取り除いた後もつながっているとき、報酬の最大値を求めてください。

- N, M ≤ 2×10^5

## 考え方

「取り除く辺」ではなく「**残す辺**」を考えます。

- C がマイナスの辺は、取り除くと損なので、全部残す
- 残りの辺は、つながりを保つのに必要なものだけを、**C の小さい順**に残す

これは最小全域木を求めるクラスカル法と同じです。C の小さい順に見て、

- C < 0 → 残してつなぐ
- まだつながっていない2つをつなぐ → 残す
- すでにつながっている → 取り除いて C をもらう

## 小さい例で確認

入力
```text
3 3
1 2 1
2 3 5
1 3 3
```

出力
```text
5
```

1 と 3 の辺を残し、5 の辺を取り除きます。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
edges = []
for _ in range(M):
    a, b, c = map(int, input().split())
    edges.append((c, a, b))
edges.sort()

parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = 0
for c, a, b in edges:
    a, b = find(a), find(b)
    if a != b:
        parent[a] = b
    elif c > 0:
        ans += c
print(ans)
```

計算量：O(M log M)

## 間違えやすいところ

- マイナスの辺は、すでにつながっていても取り除きません。

## 覚えておきたいこと

「つながりを保って最大に取り除く」は、**最小全域木を残す**。

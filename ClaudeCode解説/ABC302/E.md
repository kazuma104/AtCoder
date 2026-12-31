# ABC302 E - Isolation

[問題ページ](https://atcoder.jp/contests/abc302/tasks/abc302_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣の集合と、1人ぼっちの数を持つ**

## 問題の要約

N 頂点のグラフに、「辺を足す」「頂点 v の辺を全部消す」を Q 回行い、そのたびに、辺が1本もない頂点の個数を答えてください。

- N, Q ≤ 3×10^5

## 考え方

頂点ごとに、隣の頂点の**集合（set）**を持ちます。「辺のない頂点の個数」は、変わるときだけ更新します。

- 辺を足す：辺のなかった頂点が、辺を持つようになれば −1
- v の辺を全部消す：v の隣 u の集合から v を消し、u が空になれば +1。v に辺があったなら +1

消す操作が重そうですが、辺を消せるのは、足した回数までです。だから、全体で O(Q) 回しか消しません。

## 小さい例で確認

入力
```text
3 7
1 1 2
1 1 3
1 2 3
2 1
1 1 2
2 2
1 1 2
```

出力
```text
1
0
0
1
0
3
1
```

最後から2つ目で、頂点2の辺を全部消すと、全員が1人ぼっちになります。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N, Q = map(int, input().split())
    near = [set() for _ in range(N + 1)]
    alone = N
    out = []
    for _ in range(Q):
        query = list(map(int, input().split()))
        if query[0] == 1:
            _, u, v = query
            alone -= (not near[u]) + (not near[v])
            near[u].add(v)
            near[v].add(u)
        else:
            v = query[1]
            for u in near[v]:
                near[u].discard(v)
                if not near[u]:
                    alone += 1
            if near[v]:
                alone += 1
            near[v] = set()
        out.append(alone)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- もともと辺のない頂点に「全部消す」が来たときは、数は変わりません。

## 覚えておきたいこと

消す操作は、**足した回数より多くは起こらない**ので、合計で考えると速い。

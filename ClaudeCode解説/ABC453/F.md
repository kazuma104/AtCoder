# ABC453 F - Avoid Division

[問題ページ](https://atcoder.jp/contests/abc453/tasks/abc453_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：葉だけが大切。ずらして並べると、どの辺もまたぐ**

## 問題の要約

木の頂点を K 色で塗ります。色 i は C_i 個までです。どの辺についても、「その辺を切ったとき、両方の側に、同じ色の頂点がある」ようにできるかを判定し、できるなら塗り方を1つ出力してください（N の合計は 3×10^5 以下）。

## 考え方

### できない場合

葉（つながる辺が1本だけの頂点）の辺を切ると、片方は葉だけです。だから、葉の色は、ほかの頂点にも使わなければなりません。`C_i = 1` の色は、葉に使えません。

だから、「`C_i ≥ 2` の色の C_i の合計」が、葉の個数より小さければ、できません。逆に、足りていれば、いつでもできます。

### 塗り方

葉でない頂点を根にして、葉を、深さ優先探索の順に並べます。どの辺の下側の葉も、この列の中で**続いた区間**になります。だから、「続いた区間（全部ではない）が、色の全部の頂点をちょうど含む」ことがないように並べます。

使う色を 1〜g、それぞれの個数を m_i（2 以上）として、

```
1, 2, …, g, （1 を m_1 − 1 個）, （2 を m_2 − 1 個）, …, （g を m_g − 1 個）
```

と並べます。区間が、色 i を全部含むとします。すると、間にある「前半の g」と「後半の 1」も含みます。この2色も全部含むなら、列の先頭の 1 と、最後の g を含むので、区間は列の全体です。つまり、一部だけの区間には、必ず外にも同じ色があります。

### 1つだけ余るとき

最後の色を葉1つだけに使うことになったら、もう1つを**根**に塗ります（列の最後に根を加えたのと同じです）。

残りの頂点は、余った色で好きに塗れます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
4 3
1 2
1 3
1 4
1 2 2
```

出力
```text
3 2 3 2
```

葉 2, 3, 4 に色 2 を 2 つ、色 3 を 1 つ使うので、根（頂点 1）にも色 3 を塗ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, K = data[p], data[p + 1]
        p += 2
        graph = [[] for _ in range(N + 1)]
        for i in range(p, p + 2 * N - 2, 2):
            u, v = data[i], data[i + 1]
            graph[u].append(v)
            graph[v].append(u)
        p += 2 * N - 2
        C = [0] + data[p:p + K]
        p += K
        root = 1
        while N > 2 and len(graph[root]) == 1:
            root += 1
        # 葉を、深さ優先探索の順に並べる
        leaves = []
        stack = [(root, 0)]
        while stack:
            v, parent = stack.pop()
            if len(graph[v]) == 1:
                leaves.append(v)
            for u in graph[v]:
                if u != parent:
                    stack.append((u, v))
        rest = len(leaves)
        used = []  # (色, 個数)
        for i in range(1, K + 1):
            if rest > 0 and C[i] >= 2:
                m = max(2, min(rest, C[i]))
                used.append((i, m))
                rest -= m
        if rest > 0:
            out.append("-1")
            continue
        if rest < 0:
            leaves.append(root)
        line = [i for i, m in used]
        for i, m in used:
            line += [i] * (m - 1)
        ans = [0] * (N + 1)
        for v, i in zip(leaves, line):
            ans[v] = i
            C[i] -= 1
        i = 1
        for v in range(1, N + 1):
            if ans[v] == 0:
                while C[i] == 0:
                    i += 1
                ans[v] = i
                C[i] -= 1
        out.append(" ".join(map(str, ans[1:])))
    print("\n".join(out))


main()
```

計算量：O(N)

## 間違えやすいところ

- 根を葉にすると、葉の区間の考え方が使えません（N = 2 のときだけは、2つとも同じ色にすればよい）。

## 覚えておきたいこと

木の辺の条件は、**葉を深さ優先探索の順に並べると、区間の条件**になる。半分ずらして組にするのが基本の形。

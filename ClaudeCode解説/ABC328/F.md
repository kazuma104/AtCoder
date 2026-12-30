# ABC328 F - Good Set Query

[問題ページ](https://atcoder.jp/contests/abc328/tasks/abc328_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：差の情報を持つ UnionFind**

## 問題の要約

「`X_a − X_b = d`」という条件が Q 個、順に与えられます。今まで採用した条件と矛盾しなければ採用し、矛盾すれば捨てます。採用した条件の番号を全部答えてください。

- N, Q ≤ 2×10^5

## 考え方

**重み付き UnionFind** を使います。それぞれの頂点が、「自分の値 − 親の値」を持ちます。根までたどって足せば、「自分の値 − 根の値」が分かります。

条件 (a, b, d) について、

- a と b が違うグループ：必ず矛盾しないので採用し、つなげる
- 同じグループ：`（a の値 − 根の値） − （b の値 − 根の値）` が d と同じなら採用、違えば捨てる

つなげるときは、a の根の下に b の根を付けるなら、`X_{根b} − X_{根a}` を計算して持たせます。

```
X_a − X_b = d  →  （A + X_根a） − （B + X_根b） = d  →  X_根b − X_根a = A − B − d
```

## 小さい例で確認

入力
```text
3 5
1 2 2
3 2 -3
2 1 -1
3 3 0
1 3 5
```

出力
```text
1 2 4 5
```

3番目は X_2 − X_1 = −2 のはずなので、捨てます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 1))
    diff = [0] * (N + 1)  # 自分の値 - 親の値
    size = [1] * (N + 1)

    def find(v):  # 根と、（自分の値 - 根の値）を返す
        path = []
        while parent[v] != v:
            path.append(v)
            v = parent[v]
        total = 0
        for u in reversed(path):  # 根に近い方から、直接つなぎ直す
            total += diff[u]
            diff[u] = total
            parent[u] = v
        return v, total

    ans = []
    for q in range(1, Q + 1):
        a, b, d = data[3 * q - 1:3 * q + 2]
        ra, A = find(a)
        rb, B = find(b)
        if ra == rb:
            if A - B == d:
                ans.append(q)
            continue
        ans.append(q)
        x = A - B - d  # X_rb - X_ra
        if size[ra] < size[rb]:
            ra, rb, x = rb, ra, -x
        parent[rb] = ra
        diff[rb] = x
        size[ra] += size[rb]
    print(*ans)


main()
```

計算量：O(Q log N)

## 間違えやすいところ

- a = b のときは、d = 0 なら採用、それ以外なら捨てます（上の計算で正しく扱える）。

## 覚えておきたいこと

「2つの差」の条件は、**根との差を持つ UnionFind** で管理する。

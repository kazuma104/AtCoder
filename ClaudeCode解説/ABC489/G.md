# ABC489 G - LCA Hash

[問題ページ](https://atcoder.jp/contests/abc489/tasks/abc489_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号で作る木を合わせ、となり同士の組を区切りの場所に持つ**

## 問題の要約

頂点 1 を根とする N 頂点の木と、数列 v があります。頂点 i ごとに、その部分木の頂点を番号順に `a_1, a_2, …, a_k` と並べ、となり同士の (a_j, a_{j+1}) の最小共通祖先 w について、`u_w` に `2^j × v_i` を足します。u の全部の値を 998244353 で割った余りで求めてください。

- N ≤ 2×10^5

## 考え方

### となり同士の組は、一度できたら最小共通祖先が変わらない

葉から根へ向かって、部分木の番号の集まりを合わせていきます。頂点 i で、違う子の集まりから来た x, y が**となり同士になったら**、その最小共通祖先は i です。その後、間に別の番号が入るまで、この組は続きます。

### 番号の範囲で作る木

集まりを、番号の範囲を半分ずつに分けていく木（セグメント木の形）で持ちます。左右の両方に番号がある場所だけを作るので、場所は（個数 − 1）個で済みます。

どのとなり同士の組も、「左半分の一番大きい番号と、右半分の一番小さい番号」として、ただ 1 つの場所に現れます。だから、組を**その場所に**持たせます。

### 2^j の計算

組の順位 j は、`（その場所より外側の左にある個数） + （左半分の個数）` です。

頂点 i で「全体に v_i を足す」とき、一番上の場所に**しるし** v_i を足しておきます。しるし t を下へ伝えるとき、

- この場所の組：`t × 2^{左半分の個数}` を u に足す
- 左半分へ：t をそのまま
- 右半分へ：`t × 2^{左半分の個数}`

とすれば、2^j が自然に作られます。

### 木を合わせる

2つの木を合わせるとき、同じ範囲の場所では、しるしを下へ伝えてから、左同士・右同士を合わせます。片方の範囲がもう片方の左半分（右半分）に入るなら、そちらだけへ進みます。新しい組が、もとのどちらかの組と同じなら、最小共通祖先もそのまま、違えば今の頂点です。

合わせる回数は、全部で O(N log N) です。結果がばらばらな if は遅いので、`e & e >> 63`（e がマイナスなら e、そうでなければ 0）を使って、計算だけで書いています。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
1 1
1 2 3
```

出力
```text
6 0 0
```

頂点 1 で (1, 2, 3) となり、2 × 1 + 4 × 1 = 6 を u_1 に足します。

## コード

```python
import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    children = [[] for _ in range(N)]
    parent = [0] + [p - 1 for p in data[1:N]]
    for v in range(1, N):
        children[parent[v]].append(v)
    V = data[N:]
    order = [0]
    for v in order:
        order.extend(children[v])
    power = [1] * (N + 1)
    for i in range(1, N + 1):
        power[i] = power[i - 1] * 2 % MOD

    u = [0] * N
    # 場所 1 〜 N は、番号 0 〜 N-1 が 1 つだけのもの。N + 1 からは、2 つに分かれる場所
    # 分かれるビット、左と右、個数、しるし、組の最小共通祖先、最小と最大の番号
    size = 2 * N + 1
    bit = [-1] * size
    child = [0] * (2 * size)  # 場所 x の左は child[2x]、右は child[2x + 1]
    count = [1] * size
    mark = [0] * size
    owner = [0] * size
    low = [0] + list(range(N)) + [0] * N
    high = low[:]
    free = list(range(N + 1, size))  # まだ使っていない場所

    def push(x):  # しるしを下へ伝える
        t = mark[x]
        mark[x] = 0
        l, r = child[2 * x], child[2 * x + 1]
        w = t * power[count[l]] % MOD
        o = owner[x]
        u[o] = (u[o] + w) % MOD
        mark[l] = (mark[l] + t) % MOD
        mark[r] = (mark[r] + w) % MOD

    def merge(x, y, v):  # 結果は child[0] に入れる
        rest = [(x, y, 0)]  # 合わせる 2 つと、結果を入れる所
        while rest:
            x, y, to = rest.pop()
            while True:
                if bit[x] < bit[y]:
                    x, y = y, x
                b = bit[x]
                a, c = low[x], low[y]
                if (a ^ c) >> (b + 1):  # 範囲が別々なら、新しく分かれる場所を作る
                    if a > c:
                        x, y = y, x
                    z = free.pop()
                    bit[z] = (a ^ c).bit_length() - 1
                    child[2 * z], child[2 * z + 1] = x, y
                    count[z] = count[x] + count[y]
                    mark[z] = 0
                    owner[z] = v
                    low[z], high[z] = low[x], high[y]
                    child[to] = z
                    break
                push(x)
                child[to] = x
                l, r = child[2 * x], child[2 * x + 1]
                p, s = high[l], low[r]  # この場所の組
                count[x] += count[y]
                d = high[y]
                e = c - a
                low[x] = a + (e & e >> 63)  # min(a, c)
                e = d - high[x]
                high[x] = d - (e & e >> 63)  # max(d, high[x])
                if bit[y] < b:  # y は、左か右の片方だけに入る
                    f = c >> b & 1
                    # 右なら c < s、左なら d > p のとき、組が変わる（e がマイナス）
                    e = (c - s) * f + (p - d) * (1 - f)
                    owner[x] += (v - owner[x]) & e >> 63
                    to = 2 * x + f
                    x = child[to]
                else:  # 左同士、右同士を合わせる
                    push(y)
                    l2, r2 = child[2 * y], child[2 * y + 1]
                    q, t = high[l2], low[r2]
                    if p < q and s > t:
                        owner[x] = owner[y]
                    elif not (p > q and s < t):
                        owner[x] = v
                    free.append(y)
                    rest.append((r, r2, 2 * x + 1))
                    to = 2 * x
                    x, y = l, l2
        return child[0]

    root = list(range(1, N + 1))
    for v in reversed(order):
        x = root[v]
        for c in children[v]:
            x = merge(x, root[c], v)
        root[v] = x
        if x > N:
            mark[x] = (mark[x] + V[v]) % MOD
    # 残っているしるしを、全部伝える
    stack = [root[0]]
    while stack:
        x = stack.pop()
        if x > N:
            push(x)
            stack.append(child[2 * x])
            stack.append(child[2 * x + 1])
    print("\n".join(map(str, u)))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 集まりを毎回並べ直すと、一列の木で O(N²) になります。

## 覚えておきたいこと

部分木の集まりの問題は、**番号で作る木を合わせる**（セグメント木のマージ）。となり同士の組は、左右の区切りの場所に持たせる。

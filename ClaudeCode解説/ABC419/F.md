# ABC419 F - All Included

[問題ページ](https://atcoder.jp/contests/abc419/tasks/abc419_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字列を探す機械と、見つけた集合の DP**

## 問題の要約

英小文字の文字列 S_1, …, S_N を、全部部分文字列として含む、長さ L の文字列の個数を 998244353 で割った余りで求めてください。

- N ≤ 8、L ≤ 100、S_i の長さ ≤ 10

## 考え方

文字列を左から1文字ずつ作っていきます。必要な情報は、

- 今の最後の部分が、どの S_i の、どこまでと合っているか
- 今までに、どの S_i が出てきたか（集合、2^8 通り）

1つ目は、**エイホ・コラシック法**のオートマトンの状態で表せます。全部の S_i の**トライ木**を作り、「合わなくなったら、できるだけ長く合っている所へもどる」移り先を計算しておくものです。状態は多くても 81 個です。

`dp[状態][集合]` = その状態になる文字列の個数、として、1文字ずつ進めます。`100 × 81 × 256 × 26` = 5400万回くらいです。同じ移り先の文字をまとめると、さらに減ります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 4
ab
c
```

出力
```text
153
```

ab と c を両方含む、長さ 4 の文字列の個数です。

## コード

```python
def main():
    MOD = 998244353
    N, L = map(int, input().split())
    go = [[-1] * 26]
    found = [0]  # その状態で見つかる文字列の集合
    for i in range(N):
        v = 0
        for c in input().strip():
            c = ord(c) - 97
            if go[v][c] < 0:
                go[v][c] = len(go)
                go.append([-1] * 26)
                found.append(0)
            v = go[v][c]
        found[v] |= 1 << i
    # 合わなくなったときのもどり先を、浅い順に計算する
    back = [0] * len(go)
    queue = []
    for c in range(26):
        if go[0][c] < 0:
            go[0][c] = 0
        else:
            queue.append(go[0][c])
    for v in queue:
        b = back[v]
        found[v] |= found[b]
        for c in range(26):
            u = go[v][c]
            if u < 0:
                go[v][c] = go[b][c]
            else:
                back[u] = go[b][c]
                queue.append(u)
    # 同じ移り先の文字をまとめる
    steps = []
    for v in range(len(go)):
        count = {}
        for u in go[v]:
            count[u] = count.get(u, 0) + 1
        steps.append([(u, found[u], k) for u, k in count.items()])
    full = (1 << N) - 1
    dp = [[0] * (full + 1) for _ in go]
    dp[0][0] = 1
    for _ in range(L):
        new = [[0] * (full + 1) for _ in go]
        for v in range(len(go)):
            for m in range(full + 1):
                x = dp[v][m]
                if x:
                    for u, f, k in steps[v]:
                        new[u][m | f] = (new[u][m | f] + x * k) % MOD
        dp = new
    print(sum(row[full] for row in dp) % MOD)


main()
```

計算量：O(L × 状態の数 × 2^N × 26)

## 間違えやすいところ

- ある文字列が、ほかの文字列の途中に入っていることもあるので、もどり先で見つかるものも加えます。

## 覚えておきたいこと

「いくつかの文字列を全部含む」は、**エイホ・コラシック + 集合の DP**。

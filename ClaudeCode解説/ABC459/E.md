# ABC459 E - Select from Subtrees

[問題ページ](https://atcoder.jp/contests/abc459/tasks/abc459_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：下のリスから順に、残りから選ぶ**

## 問題の要約

根付き木の頂点 i に、区別できるアメが C_i 個あります。リス i は、頂点 i の部分木から、D_i 個のアメを取ります（同じアメは取れない）。取り方の個数を、998244353 で割った余りで求めてください。

- N ≤ 2×10^5、D の合計 ≤ 10^6

## 考え方

頂点 i のリスが選べるアメは、部分木の全部のアメです。i より下のリスが取るアメは、全部この中に入っています。だから、**下から順に**決めれば、

```
i が選べる個数 = （部分木のアメの合計） − （i より下のリスが取る合計）
```

と、下のリスの選び方によらずに決まります。関係のない（上下でない）リスは、違うアメを選ぶので、影響しません。

i の選び方は `C(選べる個数, D_i)` 通りです。全部掛けます。

選べる個数は 10^14 くらいになりますが、`n (n − 1) … (n − D + 1) ÷ D!` を、そのまま計算すれば、D の合計が 10^6 なので間に合います。

## 小さい例で確認

入力
```text
3
1 1
2 1 3
2 1 2
```

出力
```text
9
```

リス 2 は 1 通り、リス 3 は C(3, 2) = 3 通り、リス 1 は残り 3 個から C(3, 2) = 3 通りです。

## コード

```python
import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    P = [0, 0] + data[1:N]
    rest = [0] + data[N:2 * N]  # 部分木に残っているアメ
    D = [0] + data[2 * N:3 * N]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, N + 1):
        graph[P[i]].append(i)
    order = [1]
    for v in order:
        order += graph[v]
    up = down = 1
    fact = [1] * (max(D) + 1)
    for i in range(1, len(fact)):
        fact[i] = fact[i - 1] * i % MOD
    for v in reversed(order):
        n, d = rest[v], D[v]
        if n < d:
            print(0)
            return
        for x in range(n - d + 1, n + 1):
            up = up * (x % MOD) % MOD
        down = down * fact[d] % MOD
        rest[P[v]] += n - d
    print(up * pow(down, -1, MOD) % MOD)


main()
```

計算量：O(N + D の合計)

## 間違えやすいところ

- 親の番号が自分より小さいとは限りません。根からの順番を作ります。

## 覚えておきたいこと

部分木から選ぶ問題は、**下から決めれば、残りの個数がいつも同じ**。

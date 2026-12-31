# ABC228 G - Digits on Grid

[問題ページ](https://atcoder.jp/contests/abc228/tasks/abc228_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：今いるかもしれない場所の集合**

## 問題の要約

マス目に 1〜9 の数字が書かれています。先手は同じ行の好きなマスへ、後手は同じ列の好きなマスへ動かし、着いたマスの数字を書きます。これを N 回繰り返してできる 2N 桁の数は、何通りありますか（998244353 で割った余り）。

- H, W ≤ 10、N ≤ 300

## 考え方

動き方が違っても、同じ数になることがあります。だから、動き方ではなく「**できた数**」を数える必要があります。

### 集合で考える

今までに書いた数字の列を決めると、「コマがいる**可能性のある行の集合**」が1つに決まります。次に数字 d を書くと、

- 先手の番：行の集合 R → 「R の行のどこかに d がある列」の集合
- 後手の番：列の集合 → 「その列のどこかに d がある行」の集合

に変わります。集合が空になったら、その数は作れません。

`dp[集合]` = 「可能性のある場所がちょうどその集合になる数字の列の数」とします。数字の列1つにつき集合は1つだけなので、**二重に数えません**。集合は最大 1024 通りです。

最初は、どの行にもいられるので、全部の行の集合から始めます。

## 小さい例で確認

入力
```text
2 2 1
31
41
```

出力
```text
5
```

33, 34, 43, 44, 11 の5通りです。

## コード

```python
def main():
    H, W, N = map(int, input().split())
    C = [list(map(int, input())) for _ in range(H)]
    MOD = 998244353

    def make_table(rows, columns, cell):
        # table[集合] = 次の集合のリスト（数字ごと、空は除く）
        table = []
        for s in range(1 << rows):
            nexts = [0] * 10
            for i in range(rows):
                if s >> i & 1:
                    for j in range(columns):
                        nexts[cell(i, j)] |= 1 << j
            table.append([x for x in nexts if x])
        return table

    first = make_table(H, W, lambda i, j: C[i][j])
    second = make_table(W, H, lambda i, j: C[j][i])

    dp = [0] * (1 << H)
    dp[-1] = 1
    for turn in range(2 * N):
        if turn % 2 == 0:
            table, new = first, [0] * (1 << W)
        else:
            table, new = second, [0] * (1 << H)
        for s, ways in enumerate(dp):
            if ways:
                for to in table[s]:
                    new[to] += ways
        dp = [x % MOD for x in new]
    print(sum(dp) % MOD)


main()
```

計算量：O(N × 2^10 × 9)

## 間違えやすいところ

- 場所ごとの動き方を数えると、同じ数を何度も数えてしまいます。

## 覚えておきたいこと

「できる列の種類」を数えるときは、**いる可能性のある場所の集合**を状態にする。

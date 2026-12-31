# ABC187 F - Close Group

[問題ページ](https://atcoder.jp/contests/abc187/tasks/abc187_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分集合に分けるDP**

## 問題の要約

グラフから辺をいくつか取り除き、どの連結成分も「全部の頂点が直接つながっている」ようにします。連結成分の数の最小値を求めてください。

- N ≤ 18

## 考え方

つまり、頂点を「**お互いに全部つながっているグループ**」に分け、グループの数を最小にする問題です。

頂点の集合を、ビットで表します（`2^18` = 約26万通り）。

`dp[S]` = 集合 S を分けたときの最小のグループ数

- S がお互いに全部つながっている → 1
- そうでない → S を T と残りに分けて、`dp[T] + dp[残り]` の最小

### 部分集合の数え上げ

全部の S について、その部分集合 T を全部試すと、合計は `3^18` = 約3.9億回です。

次のように減らせます。S の中で**番号が一番小さい頂点**は、必ずどれかのグループに入ります。だから、T は「その頂点を含むもの」だけで十分で、回数は半分になります。

それでも約2億回なので、**PyPy** で提出してください（CPython では間に合いません）。

## 小さい例で確認

入力
```text
3 2
1 2
1 3
```

出力
```text
2
```

2 と 3 がつながっていないので、{1,2} と {3} に分けます。

## コード

```python
def main():
    N, M = map(int, input().split())
    near = [1 << i for i in range(N)]  # つながっている頂点（自分を含む）
    for _ in range(M):
        a, b = map(int, input().split())
        near[a - 1] |= 1 << (b - 1)
        near[b - 1] |= 1 << (a - 1)

    FULL = 1 << N
    common = [FULL - 1] * FULL  # S の全員とつながっている頂点
    dp = [N] * FULL
    dp[0] = 0
    for s in range(1, FULL):
        low = s & -s  # 番号が一番小さい頂点
        common[s] = common[s ^ low] & near[low.bit_length() - 1]
        if s & common[s] == s:
            dp[s] = 1
            continue
        rest = s ^ low
        best = N
        t = rest  # low と別のグループになる頂点の集合
        while t:
            value = dp[t] + dp[s ^ t]
            if value < best:
                best = value
                if best == 2:
                    break
            t = (t - 1) & rest
        dp[s] = best
    print(dp[FULL - 1])


main()
```

計算量：O(3^N)

## 間違えやすいところ

- 片方の部分は、まだ全員がつながっていなくても、その `dp` の値を使えば大丈夫です。

## 覚えておきたいこと

集合を分ける問題は、**部分集合を全部試す**（3^N）で解ける。

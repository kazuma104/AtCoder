# ABC331 E - Set Meal

[問題ページ](https://atcoder.jp/contests/abc331/tasks/abc331_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：主菜ごとに、高い副菜から順に見る**

## 問題の要約

主菜 N 種類（価格 a_i）と副菜 M 種類（価格 b_j）から1つずつ選びます。L 組の食べ合わせの悪い組は選べません。一番高い定食の価格を求めてください。

- N, M, L ≤ 10^5

## 考え方

副菜を高い順に並べておきます。主菜 i について、高い副菜から順に見て、**悪い組でない最初のもの**を見つけたら、それがその主菜での最高です。

飛ばすのは、悪い組に当たったときだけです。悪い組は全部で L 個しかないので、見る回数は、全部の主菜を合わせても `N + L` 回以下です。

悪い組は集合（set）に入れておけば、すぐに調べられます。

## 小さい例で確認

入力
```text
2 3 3
2 1
10 30 20
1 2
2 1
2 3
```

出力
```text
31
```

主菜1は副菜2がだめなので 2 + 20、主菜2は 1 + 30 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, L = data[:3]
    A = data[3:3 + N]
    B = data[3 + N:3 + N + M]
    pairs = data[3 + N + M:]
    bad = {(pairs[2 * i] - 1, pairs[2 * i + 1] - 1) for i in range(L)}
    order = sorted(range(M), key=lambda j: -B[j])
    best = 0
    for i in range(N):
        for j in order:
            if (i, j) not in bad:
                best = max(best, A[i] + B[j])
                break
    print(best)


main()
```

計算量：O(M log M + N + L)

## 間違えやすいところ

- 主菜によっては、選べる副菜が1つもないことがあります。

## 覚えておきたいこと

「だめな組が少ない」なら、**よい順に見て、だめなら次へ**。飛ばす回数は、だめな組の数以下。

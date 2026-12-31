# ABC473 D - Coefficient Stair

[問題ページ](https://atcoder.jp/contests/abc473/tasks/abc473_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前から順に決め、行き止まりには入らない**

## 問題の要約

`1×A_1 + 2×A_2 + … + N×A_N = K` となる、0 以上の整数の列 A を、辞書順に全部出力してください（答えは 3×10^5 個以下）。

- N ≤ 10、K ≤ 2×10^5

## 考え方

A_1, A_2, … の順に、小さい値から決めていけば、辞書順に出てきます（**深さ優先探索**）。

しかし、途中で「残りをどう決めても、ちょうど K にできない」行き止まりがたくさんあると、時間がむだになります。

そこで、先に「`i, i+1, …, N` だけを使って、ちょうど r を作れるか」の表 `possible[i][r]` を作っておきます（ナップサックと同じ DP）。作れるときだけ、次へ進めば、行き止まりには入りません。

## 小さい例で確認

入力
```text
3 4
```

出力
```text
0 2 0
1 0 1
2 1 0
4 0 0
```

2×2、1 + 3、2 + 2、4 です。

## コード

```python
import sys


def main():
    N, K = map(int, input().split())
    possible = [None] * (N + 2)
    row = [False] * (K + 1)
    row[0] = True
    possible[N + 1] = row
    for i in range(N, 0, -1):
        row = row[:]
        for r in range(i, K + 1):
            if row[r - i]:
                row[r] = True
        possible[i] = row
    out = []
    A = [""] * N

    def search(i, r):  # A_i を決める。残りは r
        if i == N:
            A[N - 1] = str(r // N)
            out.append(" ".join(A))
            return
        ok = possible[i + 1]
        for a in range(r // i + 1):
            if ok[r - a * i]:
                A[i - 1] = str(a)
                search(i + 1, r - a * i)

    search(1, K)
    sys.stdout.write("\n".join(out) + "\n")


main()
```

計算量：O(N K + 出力の大きさ + むだな確認)

## 間違えやすいところ

- N = 1 のときは、A_1 = K の 1 通りです。

## 覚えておきたいこと

全部を出力する探索は、**先に「できるか」の表を作り、行き止まりに入らない**。

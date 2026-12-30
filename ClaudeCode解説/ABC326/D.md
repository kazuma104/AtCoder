# ABC326 D - ABC Puzzle

[問題ページ](https://atcoder.jp/contests/abc326/tasks/abc326_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1行ずつ、置き方を試す**

## 問題の要約

N×N のマスに A, B, C を書き、どの行と列にも1つずつあるようにします。それぞれの行の一番左の文字が R、それぞれの列の一番上の文字が C と一致する書き方を1つ答えてください（なければ No）。

- 3 ≤ N ≤ 5

## 考え方

1つの行の書き方は、A, B, C の場所を選ぶ `5 × 4 × 3` = 60 通り以下です。そのうち、一番左の文字が R_i と合うものは20通りです。

上の行から順に試します。行を置くときに、列ごとに

- 同じ文字がすでにないか
- その列で初めての文字なら、C の文字と合っているか

を調べ、だめならすぐにやめます（**枝刈り**）。5行全部置けたら、どの列にも A, B, C が1つずつあるかを調べます。

20^5 = 320万通りより、ずっと少ない回数で終わります。

## 小さい例で確認

入力
```text
3
ABC
ABC
```

出力
```text
Yes
ABC
BCA
CAB
```

どの行と列にも A, B, C があり、左端と上端も合っています。

## コード

```python
from itertools import permutations


def main():
    N = int(input())
    R = input()
    C = input()
    patterns = []
    for a, b, c in permutations(range(N), 3):
        row = ["."] * N
        row[a], row[b], row[c] = "A", "B", "C"
        patterns.append("".join(row))
    grid = []
    column = [""] * N  # 列ごとの、上から順の文字

    def search(i):
        if i == N:
            return all(len(c) == 3 for c in column)
        for row in patterns:
            if row.strip(".")[0] != R[i]:
                continue
            if any(
                x != "." and (x in column[j] or (column[j] == "" and x != C[j]))
                for j, x in enumerate(row)
            ):
                continue
            old = column[:]
            for j, x in enumerate(row):
                if x != ".":
                    column[j] += x
            grid.append(row)
            if search(i + 1):
                return True
            grid.pop()
            column[:] = old
        return False

    if search(0):
        print("Yes")
        print("\n".join(grid))
    else:
        print("No")


main()
```

計算量：O(20^N) より、ずっと少ない

## 間違えやすいところ

- もどるときに、列の情報も元にもどします。

## 覚えておきたいこと

小さいパズルは、**1行ずつ試して、だめならすぐにもどる**。

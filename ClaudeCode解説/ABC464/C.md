# ABC464 C - Plumage Palette

[問題ページ](https://atcoder.jp/contests/abc464/tasks/abc464_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色ごとの個数が 0 と 1 の間で変わるときだけ数える**

## 問題の要約

N 羽の鳥がいて、鳥 i は、D_i 日目の前は色 A_i、D_i 日目からは色 B_i です。1〜M 日目のそれぞれで、色が何種類あるかを答えてください。

- N, M ≤ 3×10^5

## 考え方

色ごとの鳥の数と、「1羽以上いる色の種類の数」を持ちます。最初は全部の鳥が A_i です。

1日目から順に、その日に変わる鳥だけを処理します。

- A_i を 1 減らす。**0 になったら**、種類が 1 減る
- B_i を 1 増やす。**1 になったら**、種類が 1 増える

鳥が変わるのは1回だけなので、全部で O(N + M) です。

## 小さい例で確認

入力
```text
3 3
1 2 3
1 3 3
2 1 1
```

出力
```text
1
2
2
```

1 日目は 1, 1, 1、2 日目は 3, 1, 1、3 日目は 3, 3, 1 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    count = [0] * (N + 1)
    change = [[] for _ in range(M + 1)]
    for i in range(2, 2 + 3 * N, 3):
        count[data[i]] += 1
        change[data[i + 1]].append(i)
    kinds = sum(c > 0 for c in count)
    for day in range(1, M + 1):
        for i in change[day]:
            a, b = data[i], data[i + 2]
            count[a] -= 1
            if count[a] == 0:
                kinds -= 1
            count[b] += 1
            if count[b] == 1:
                kinds += 1
        print(kinds)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- A_i = B_i の鳥もいますが、同じ処理で正しく動きます。

## 覚えておきたいこと

「種類の数」は、個数が **0 → 1、1 → 0** になるときだけ変わる。

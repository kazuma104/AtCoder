# ABC240 Ex - Sequence of Substrings

[問題ページ](https://atcoder.jp/contests/abc240/tasks/abc240_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辞書順に処理するLIS**

## 問題の要約

0 と 1 の文字列 S から、重ならない部分文字列を左から順に選びます。辞書順でだんだん大きくなる（同じはだめ）ようにするとき、最大で何個選べますか。

- N ≤ 2.5×10^4

## 考え方

### 長さは短くてよい

i 番目に選ぶ文字列の長さは、1つ前の長さ + 1 以下で十分です（長ければ、後ろを削っても順番は変わらない）。長さ m の文字列を使うには、その前に長さ 1, 2, …, m−1 くらいが並んでいるので、`1 + 2 + ... + m ≤ N` となり、m は**約 223 以下**です。

だから、調べる部分文字列は `25000 × 223` = 約560万個です。

### 辞書順に処理する

部分文字列を**辞書順の小さい順**に見ていきます。すると、「前に選んだものより大きい」という条件は自動的に満たされ、場所の条件だけが残ります。

`best[k]` = k 個選んだときの、**最後の右端の最小**とします（LIS と同じ考え方）。部分文字列 [l, r) について、`best[k] ≤ l` となる最大の k を二分探索し、`best[k+1]` を r で更新します。

### 辞書順に並べる方法

始まる場所のリストを、「次の文字が 0 か 1 か」で2つに分けていきます。短いもの → 0 が続くもの → 1 が続くもの、の順にたどれば辞書順です。

同じ文字列同士をつなげないように、同じ文字列は**右にあるものから**処理します。

## 小さい例で確認

入力
```text
4
0101
```

出力
```text
3
```

"0" < "1" で2個、"0" < "10"… は重なってだめ、"0" < "1" < "…" も続きません。

## コード

```python
from bisect import bisect_right


def main():
    N = int(input())
    S = input()
    MAX = 0
    while (MAX + 1) * (MAX + 2) // 2 <= N:
        MAX += 1

    best = [0]  # best[k] = k 個選んだときの、最後の右端の最小
    # (始まる場所のリスト（右から順）, 長さ)
    stack = [(list(range(N - 1, -1, -1)), 0)]
    while stack:
        starts, length = stack.pop()
        if length > 0:
            for l in starts:
                k = bisect_right(best, l)  # best[k-1] <= l
                r = l + length
                if k == len(best):
                    best.append(r)
                elif r < best[k]:
                    best[k] = r
        if length < MAX:
            zero = [l for l in starts if l + length < N and S[l + length] == "0"]
            one = [l for l in starts if l + length < N and S[l + length] == "1"]
            if one:
                stack.append((one, length + 1))
            if zero:  # 後に積んだ方が先に取り出される
                stack.append((zero, length + 1))
    print(len(best) - 1)


main()
```

計算量：O(N√N log N)

## 間違えやすいところ

- 同じ文字列を左から処理すると、「同じ文字列を2回」選んでしまいます。

## 覚えておきたいこと

2つの順番（辞書順と場所）の条件は、**1つの順に処理して、もう1つは LIS**。

# ABC272 E - Add and Mex

[問題ページ](https://atcoder.jp/contests/abc272/tasks/abc272_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：役に立つ時刻だけを調べる**

## 問題の要約

数列 A に対して、「A_i に i を足す」ことを M 回行います。毎回の後で、A に入っていない最小の 0 以上の整数を答えてください。

- N, M ≤ 2×10^5

## 考え方

A は N 個なので、入っていない最小の数は **0〜N** のどれかです。だから、N 以上の数やマイナスの数は、答えに関係ありません。

i 番目の数は、毎回 i ずつ増えます。`0 ≤ A_i + i × t < N` となる時刻 t は、**N ÷ i 個くらい**しかありません。全部の i で合計すると、

```
N/1 + N/2 + N/3 + … + N/N ≒ N log N
```

で、約250万個です。

だから、時刻 t ごとに「役に立つ数」のリストを作っておき、時刻ごとに、0 から順にあるかどうかを調べればよいです。

## 小さい例で確認

入力
```text
3 3
-1 -1 -6
```

出力
```text
2
2
0
```

1回目の後は 0, 1, −3 なので 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    values = [[] for _ in range(M + 1)]  # 時刻ごとの、役に立つ数
    for i in range(1, N + 1):
        a = data[1 + i]
        t = 1 if a >= 0 else max(1, (-a + i - 1) // i)  # 0 以上になる最初の時刻
        x = a + i * t
        while x < N and t <= M:
            values[t].append(x)
            x += i
            t += 1
    out = []
    for t in range(1, M + 1):
        exist = set(values[t])
        m = 0
        while m in exist:
            m += 1
        out.append(m)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 時刻は1から始まります（足す前の状態は答えない）。

## 覚えておきたいこと

`N/1 + N/2 + …` は **N log N** くらい。関係のある所だけ調べれば間に合う。

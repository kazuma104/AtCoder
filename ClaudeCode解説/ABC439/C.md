# ABC439 C - 2026

[問題ページ](https://atcoder.jp/contests/abc439/tasks/abc439_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つの平方数の和を、全部作って数える**

## 問題の要約

「0 < x < y、x² + y² = n となる整数の組がちょうど1つ」の n を、良い整数といいます。N 以下の良い整数を全部求めてください。

- N ≤ 10^7

## 考え方

n ごとに x, y を探すのではなく、逆に、**(x, y) から n = x² + y² を全部作り**、n ごとに何回できたかを数えます。

N ≤ 10^7 なので、y は 3162 以下です。組は約 400 万個だけです。最後に、ちょうど1回できた n を小さい順に出力します。

numpy で、x ごとに、まとめて数えます（x を決めると、y が違えば n も違うので、同じ場所を2回足すことはありません）。

## 小さい例で確認

入力
```text
50
```

出力
```text
14
5 10 13 17 20 25 26 29 34 37 40 41 45 50
```

50 は 1² + 7² だけです（5² + 5² は x < y でないので数えません）。

## コード

```python
import numpy as np

N = int(input())
square = np.arange(3200, dtype=np.int64) ** 2
count = np.zeros(N + 1, dtype=np.int8)
for x in range(1, 3200):
    n = x * x + square[x + 1:]
    n = n[n <= N]
    if len(n) == 0:
        break
    count[n] += 1
ans = np.flatnonzero(count == 1).tolist()
print(len(ans))
print(*ans)
```

計算量：O(N)

## 間違えやすいところ

- 良い整数がないときも、2行目に空の行を出力します。

## 覚えておきたいこと

「n になる組は何個か」を全部の n で知りたいときは、**組の方から n を作って数える**。

# ABC200 D - Happy Birthday! 2

[問題ページ](https://atcoder.jp/contests/abc200/tasks/abc200_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：8個あれば必ず見つかる**

## 問題の要約

N 個の数から、違う2つの選び方（1つ以上選ぶ）で、合計を200で割った余りが同じになるものを1組見つけてください。

- N ≤ 200

## 考え方

**鳩の巣原理**を使います。

8個の数から1つ以上選ぶ方法は `2^8 − 1 = 255` 通りです。余りは200種類しかないので、255通りの中に、**必ず余りが同じもの**があります。

だから、N が 8 より大きくても、最初の8個だけを全部調べれば十分です。N が 8 より小さいときは、全部の選び方を調べて、見つからなければ `No` です。

## 小さい例で確認

入力
```text
2
200 400
```

出力
```text
Yes
1 1
1 2
```

どちらも余りは0です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
n = min(N, 8)
found = {}  # 余り → 選び方
answer = None
for s in range(1, 1 << n):
    chosen = [i + 1 for i in range(n) if s >> i & 1]
    r = sum(A[i - 1] for i in chosen) % 200
    if r in found:
        answer = (found[r], chosen)
        break
    found[r] = chosen

if answer:
    print("Yes")
    for chosen in answer:
        print(len(chosen), *chosen)
else:
    print("No")
```

計算量：O(2^8 × 8)

## 間違えやすいところ

- 1つも選ばない選び方は使えません。

## 覚えておきたいこと

種類より多く並べれば必ず重なる（**鳩の巣原理**）。

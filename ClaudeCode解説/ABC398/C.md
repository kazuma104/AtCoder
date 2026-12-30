# ABC398 C - Uniqueness

[問題ページ](https://atcoder.jp/contests/abc398/tasks/abc398_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1人だけが持つ数の最大**

## 問題の要約

N 人が数 A_i を持っています。自分と同じ数の人が他にいない人のうち、持っている数が最大の人の番号を求めてください（いなければ −1）。

- N ≤ 3×10^5

## 考え方

数ごとに、持っている人数を数えます（`Counter`）。

人数が 1 の数の最大を求め、その数を持っている人の番号を探します。

## 小さい例で確認

入力
```text
5
2 9 9 7 9
```

出力
```text
4
```

2 と 7 が1人だけで、7 を持つのは 4 番です。

## コード

```python
from collections import Counter

N = int(input())
A = list(map(int, input().split()))
count = Counter(A)
best = max([a for a in count if count[a] == 1], default=-1)
print(A.index(best) + 1 if best > 0 else -1)
```

計算量：O(N)

## 間違えやすいところ

- 1人だけの数がないとき、`max` に空のリストを渡すとエラーになります。

## 覚えておきたいこと

個数の条件は、**先に全部数えて**から調べる。

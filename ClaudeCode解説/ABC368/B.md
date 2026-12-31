# ABC368 B - Decrease 2 max elements

[問題ページ](https://atcoder.jp/contests/abc368/tasks/abc368_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい2つを減らす**

## 問題の要約

N 個の正の整数に、「大きい順に並べて、上の 2 つを 1 ずつ減らす」をくり返します。正の数が 1 個以下になるまでの回数を求めてください。

- N, A_i ≤ 100

## 考え方

書かれた通りに行います。1 回で合計が 2 減るので、多くても 5000 回です。毎回並べ替えても間に合います。

## 小さい例で確認

入力
```text
4
1 2 3 3
```

出力
```text
4
```

4 回で終わります。

## コード

```python
N = int(input())
A = sorted(map(int, input().split()), reverse=True)
ans = 0
while A[1] > 0:
    A[0] -= 1
    A[1] -= 1
    A.sort(reverse=True)
    ans += 1
print(ans)
```

計算量：O(合計 × N log N)

## 間違えやすいところ

- 減らすたびに、並べ替えが必要です。

## 覚えておきたいこと

「正の数が 1 個以下」は、**2 番目に大きい数が 0** と同じ。

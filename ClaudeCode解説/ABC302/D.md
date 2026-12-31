# ABC302 D - Impartial Gift

[問題ページ](https://atcoder.jp/contests/abc302/tasks/abc302_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい方から見て、大きい方を捨てる**

## 問題の要約

数列 A と B から1つずつ選びます。差が D 以下になるもののうち、和の最大値を求めてください（なければ −1）。

- N, M ≤ 2×10^5

## 考え方

A と B を並べ替えて、それぞれの**一番大きいもの**を a, b とします。

- 差が D 以下なら、これが和の最大です
- a の方が大きくて差が D をこえるなら、a と組める b はもうありません（ほかの b はもっと小さい）。だから、a を捨てます
- b の方が大きいときは、b を捨てます

これを繰り返します。1回に1つ捨てるので、`N + M` 回以下で終わります。

## 小さい例で確認

入力
```text
2 3 2
3 10
2 5 15
```

出力
```text
8
```

15 を捨て、10 を捨てると、3 と 5 の差が 2 です。

## コード

```python
N, M, D = map(int, input().split())
A = sorted(map(int, input().split()))
B = sorted(map(int, input().split()))
ans = -1
while A and B:
    if abs(A[-1] - B[-1]) <= D:
        ans = A[-1] + B[-1]
        break
    if A[-1] > B[-1]:
        A.pop()
    else:
        B.pop()
print(ans)
```

計算量：O(N log N + M log M)

## 間違えやすいところ

- 全部の組を試すと `N × M` になります。

## 覚えておきたいこと

並べ替えて**端から捨てていく**と、組の問題が速く解ける。

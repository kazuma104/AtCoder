# ABC341 B - Foreign Exchange

[問題ページ](https://atcoder.jp/contests/abc341/tasks/abc341_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前から全部両替する**

## 問題の要約

N 個の国の通貨を A_i ずつ持っています。国 i の通貨 S_i を払うと、国 i + 1 の通貨が T_i もらえます。国 N の通貨の最大を求めてください。

- N ≤ 2 × 10^5

## 考え方

国 N の通貨だけを増やしたいので、手前の国の通貨は残しても意味がありません。国 1 から順に、**できるだけ全部**次の国へ両替します。

国 i の通貨 A_i で両替できる回数は `A_i // S_i` です。

## 小さい例で確認

入力
```text
4
5 7 0 3
2 2
4 3
5 2
```

出力
```text
5
```

1 → 2 で 4、2 → 3 で 6、3 → 4 で 2 増えます。

## コード

```python
import sys

input = sys.stdin.readline
N = int(input())
A = list(map(int, input().split()))
for i in range(N - 1):
    S, T = map(int, input().split())
    A[i + 1] += A[i] // S * T
print(A[-1])
```

計算量：O(N)

## 間違えやすいところ

- 前の国から順に行わないと、増えた分を使えません。

## 覚えておきたいこと

一方通行の移動は、**前から順に全部送る**。

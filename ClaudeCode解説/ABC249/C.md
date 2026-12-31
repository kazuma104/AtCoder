# ABC249 C - Just K

[問題ページ](https://atcoder.jp/contests/abc249/tasks/abc249_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：選び方を全部試す**

## 問題の要約

N 個の文字列からいくつか選びます。「選んだ中のちょうど K 個に出てくる文字」の種類の数を最大にしてください。

- N ≤ 15

## 考え方

選び方は `2^15` = 32768 通りなので、全部試せます。

選び方ごとに、文字 a〜z がそれぞれ何個の文字列に出てくるかを数え、ちょうど K 個のものの種類を数えます。選んだ文字列をつなげると、同じ文字列の中に同じ文字は2回出てこないので、`count` で数えられます。

## 小さい例で確認

入力
```text
3 2
ab
bc
ca
```

出力
```text
3
```

全部選ぶと、a, b, c がどれも2個に出てきます。

## コード

```python
N, K = map(int, input().split())
S = [input() for _ in range(N)]
best = 0
for bits in range(1 << N):
    joined = "".join(S[i] for i in range(N) if bits >> i & 1)
    kinds = sum(joined.count(c) == K for c in "abcdefghijklmnopqrstuvwxyz")
    best = max(best, kinds)
print(best)
```

計算量：O(2^N × N × 26)

## 間違えやすいところ

- 「K 個以上」ではなく「ちょうど K 個」です。たくさん選べばよいとは限りません。

## 覚えておきたいこと

N が15くらいなら、**全部の選び方（ビット全探索）**。

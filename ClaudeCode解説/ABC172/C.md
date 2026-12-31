# ABC172 C - Tsundoku

[問題ページ](https://atcoder.jp/contests/abc172/tasks/abc172_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：片方の冊数を決める**

## 問題の要約

2つの机に本が積まれています。上から順に読み、合計 K 分以内で最大何冊読めますか。

- N, M ≤ 2×10^5

## 考え方

机 A から読む冊数 i を決めると、残り時間で、机 B から読める最大の冊数 j が決まります。

i を 0, 1, 2, ... と増やすと、残り時間は減るので、j は**減るだけ**です。だから、j を最後から少しずつ減らしていけば、全体で O(N + M) で済みます（しゃくとり法）。

## 小さい例で確認

入力
```text
2 2 6
2 3
1 4
```

出力
```text
3
```

A から2冊（5分）と B から1冊（1分）で3冊です。

## コード

```python
N, M, K = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

total = sum(B)  # 今読んでいる合計の時間
j = M
best = 0
for i in range(N + 1):
    if i > 0:
        total += A[i - 1]
    while j > 0 and total > K:
        j -= 1
        total -= B[j]
    if total > K:  # A だけでも時間が足りない
        break
    best = max(best, i + j)
print(best)
```

計算量：O(N + M)

## 間違えやすいところ

- 「時間の短い方から読む」方法は、下に短い本が隠れていると失敗します。

## 覚えておきたいこと

2つに分かれるときは、**片方を決めると、もう片方が決まる**。

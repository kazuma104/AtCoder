# ABC121 B - Can you solve this?

[問題ページ](https://atcoder.jp/contests/abc121/tasks/abc121_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：対応するものを掛けて足す**

## 問題の要約

N 個の数の列 A_i（長さ M）と、列 B、整数 C があります。`A_i1 × B_1 + … + A_iM × B_M + C > 0` となる i の個数を求めてください。

- N, M ≤ 20

## 考え方

1 行ずつ、同じ場所同士を掛けて足し、C を加えます。`zip(A, B)` で、同じ場所の組を順に取り出せます。

## 小さい例で確認

入力
```text
2 3 -10
1 2 3
3 2 1
1 2 2
```

出力
```text
1
```

1 つ目は 10 − 10 = 0 でだめ、2 つ目は 11 − 10 = 1 でよいです。

## コード

```python
N, M, C = map(int, input().split())
B = list(map(int, input().split()))
ans = 0
for _ in range(N):
    A = map(int, input().split())
    if sum(a * b for a, b in zip(A, B)) + C > 0:
        ans += 1
print(ans)
```

計算量：O(NM)

## 間違えやすいところ

- 0 のときは数えません（`>` です）。

## 覚えておきたいこと

2 つの列を同時に進めるのは `zip`。

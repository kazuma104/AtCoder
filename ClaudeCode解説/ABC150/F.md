# ABC150 F - Xor Shift

[問題ページ](https://atcoder.jp/contests/abc150/tasks/abc150_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣同士のXORで比べる**

## 問題の要約

長さ N の列 a, b があります。a を k 個ずらし、全部に x を XOR すると b になるような (k, x) を全部求めてください。

- N ≤ 2×10^5

## 考え方

### x を消す

隣同士の XOR をとると、`(a_i xor x) xor (a_{i+1} xor x) = a_i xor a_{i+1}` となって **x が消えます**。

だから、a と b のそれぞれについて、隣同士の XOR の列（輪になっているので N 個）を作ります。a の方を k 個ずらしたものが b の方と一致すれば、条件を満たします。x は `a_k xor b_0` です。

### ずらして一致する場所を探す

a の列を2回つなげた中から、b の列を探す問題です。**KMP法**を使えば O(N) で済みます。

## 小さい例で確認

入力
```text
3
0 2 1
1 2 3
```

出力
```text
1 3
```

a を1つずらすと 2, 1, 0。3 を XOR すると 1, 2, 3 です。

## コード

```python
N = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
da = [a[i] ^ a[(i + 1) % N] for i in range(N)]
db = [b[i] ^ b[(i + 1) % N] for i in range(N)]

# fail[i] = db の先頭 i 個で、先頭と末尾が一致する最大の長さ
fail = [0] * (N + 1)
j = 0
for i in range(1, N):
    while j > 0 and db[i] != db[j]:
        j = fail[j]
    if db[i] == db[j]:
        j += 1
    fail[i + 1] = j

ans = []
j = 0
for i in range(2 * N - 1):
    d = da[i % N]
    while j > 0 and (j == N or d != db[j]):
        j = fail[j]
    if j < N and d == db[j]:
        j += 1
    if j == N:
        k = i - N + 1
        ans.append(f"{k} {a[k] ^ b[0]}")
print("\n".join(ans))
```

計算量：O(N)

## 間違えやすいところ

- 答えが1つもないときは、何も出力しなくて構いません。

## 覚えておきたいこと

全体に同じ数を XOR する操作は、**隣同士の XOR** をとると消える。

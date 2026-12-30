# ABC174 F - Range Set Query

[問題ページ](https://atcoder.jp/contests/abc174/tasks/abc174_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右端の順に並べる + BIT**

## 問題の要約

色の付いた N 個の玉があります。質問ごとに、l〜r 番目の玉の色の種類の数を答えてください。

- N, Q ≤ 5×10^5

## 考え方

### 右端の順に答える

質問を、右端 r の小さい順に並べ替えます。左から玉を1つずつ見て、「r 番目まで見た」ところで、r が右端の質問に答えます。

### 色ごとに一番右だけに印を付ける

同じ色が何度も出てきたら、**一番右の玉だけ**に印を付けておきます。すると、l〜r の種類の数は、「l 以上の位置にある印の数」と同じです。l〜r にその色があれば、一番右のものは必ず l 以上にあるからです。

### 印の数を速く数える

印を付けたり外したりしながら合計を求めるので、**BIT**（フェニック木）を使います。

計算の回数が多いので、**PyPy** で提出してください（CPython では間に合いません）。

## 小さい例で確認

入力
```text
4 3
1 2 1 3
1 3
2 4
3 3
```

出力
```text
2
3
1
```

1〜3番目は 1,2,1 で2種類です。

## コード

```python
import sys

data = sys.stdin.buffer.read().split()
N, Q = int(data[0]), int(data[1])
C = data[2:2 + N]

asks = [[] for _ in range(N + 1)]  # 右端ごとの質問
for i in range(Q):
    l = int(data[2 + N + 2 * i])
    r = int(data[3 + N + 2 * i])
    asks[r].append((l, i))

tree = [0] * (N + 1)
last = [0] * (N + 1)  # 色ごとの、一番右の位置
kinds = 0  # 印の合計
ans = [0] * Q
for r in range(1, N + 1):
    c = int(C[r - 1])
    i = last[c]
    if i > 0:  # 前の印を外す
        while i <= N:
            tree[i] -= 1
            i += i & -i
    else:
        kinds += 1
    last[c] = r
    i = r
    while i <= N:
        tree[i] += 1
        i += i & -i
    for l, q in asks[r]:
        left = 0  # l より左の印の数
        i = l - 1
        while i > 0:
            left += tree[i]
            i -= i & -i
        ans[q] = kinds - left
print("\n".join(map(str, ans)))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 累積和だけでは、同じ色を何度も数えてしまいます。

## 覚えておきたいこと

区間の質問は、**右端の順に並べ替えて**まとめて答える。

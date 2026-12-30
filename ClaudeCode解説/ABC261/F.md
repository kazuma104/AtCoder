# ABC261 F - Sorting Color Balls

[問題ページ](https://atcoder.jp/contests/abc261/tasks/abc261_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全体の転倒数 − 同じ色の転倒数**

## 問題の要約

色 C_i と数 X_i の書かれたボールを、隣同士の入れかえで数の小さい順に並べます。色が違うボールの入れかえは1円、同じ色はただです。最小の費用を求めてください。

- N ≤ 3×10^5

## 考え方

隣同士の入れかえで並べ替えるときの最小の回数は、**転倒数**（前にあるのに大きい組の数）です。どの「逆の組」も、必ず1回ずつ入れかわります。

お金がかかるのは、色が違う逆の組だけなので、

```
答え = 全体の転倒数 − 同じ色の中だけの転倒数
```

### 同じ色の転倒数の求め方

ボールを色ごとに集めて（元の順番のまま）並べ、`色 × (N+1) + 数` という値にします。違う色同士は、必ず小さい順になるので転倒しません。だから、この列の転倒数が、同じ色の転倒数の合計になります。

転倒数は **BIT** で数えます。**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
4
1 2 1 2
4 3 2 1
```

出力
```text
4
```

転倒数は6で、同じ色の組 (4,2) と (3,1) の2つはただです。

## コード

```python
def inversions(A):
    # 値を順位に直してから、BIT で「前にある、自分より大きい数」を数える
    rank = {v: i + 1 for i, v in enumerate(sorted(set(A)))}
    n = len(rank)
    bit = [0] * (n + 1)
    total = 0
    for k, a in enumerate(A):
        i = r = rank[a]
        total += k
        while i > 0:  # 自分以下の個数を引く
            total -= bit[i]
            i &= i - 1
        while r <= n:
            bit[r] += 1
            r += r & -r
    return total


N = int(input())
C = list(map(int, input().split()))
X = list(map(int, input().split()))
order = sorted(range(N), key=lambda i: C[i])  # 色の順（同じ色は元の順）
print(inversions(X) - inversions([C[i] * (N + 1) + X[i] for i in order]))
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ数の組は、入れかえる必要がないので数えません。

## 覚えておきたいこと

条件付きの転倒数は、**全体から、条件に合わない分を引く**。

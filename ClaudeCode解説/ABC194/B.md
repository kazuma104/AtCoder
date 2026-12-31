# ABC194 B - Job Assignment

[問題ページ](https://atcoder.jp/contests/abc194/tasks/abc194_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2人の組を全部試す**

## 問題の要約

N 人の従業員は、仕事 A を A_i 分、仕事 B を B_i 分でできます。それぞれに 1 人ずつ割り当てます。同じ人なら時間は合計、違う人なら長い方です。かかる時間の最小を求めてください。

- N ≤ 1000

## 考え方

組み合わせは 100 万通りなので、全部試します。同じ人のときは足し算、違う人のときは `max` です。

## 小さい例で確認

入力
```text
3
8 5
4 4
7 9
```

出力
```text
5
```

仕事 A を 2 人目（4 分）、仕事 B を 1 人目（5 分）にします。

## コード

```python
N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
best = min(a + b for a, b in P)
for i in range(N):
    a = P[i][0]
    for j in range(N):
        if i != j:
            t = max(a, P[j][1])
            if t < best:
                best = t
print(best)
```

計算量：O(N²)

## 間違えやすいところ

- それぞれの最小の人が同じ人のことがあるので、単純に最小同士を選べません。

## 覚えておきたいこと

100 万通りくらいなら、**組を全部試せる**。

# ABC480 B - Invalid Vote

[問題ページ](https://atcoder.jp/contests/abc480/tasks/abc480_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1文字違いの候補を数える**

## 問題の要約

違う名前の候補者が N 人います。M 枚の票について、

- 名前が完全に同じ人がいれば、その人に 1 票
- いなくて、1 文字だけ書き換えると同じになる人が**ちょうど 1 人**なら、その人に 1 票
- それ以外は無効

とします。それぞれの票の数を求めてください。

- N, M ≤ 100、長さ ≤ 10

## 考え方

票ごとに、まず同じ名前を探します。なければ、「長さが同じで、違う文字がちょうど 1 つ」の候補者を集め、1 人だけなら票を入れます。

## 小さい例で確認

入力
```text
2 3
cat
car
cat
cap
dar
```

出力
```text
1
1
```

`cap` は 2 人とも 1 文字違いなので無効、`dar` は car だけです。

## コード

```python
N, M = map(int, input().split())
S = [input() for _ in range(N)]
c = [0] * N
for _ in range(M):
    t = input()
    if t in S:
        c[S.index(t)] += 1
    else:
        P = [i for i in range(N)
             if len(S[i]) == len(t) and sum(a != b for a, b in zip(S[i], t)) == 1]
        if len(P) == 1:
            c[P[0]] += 1
for x in c:
    print(x)
```

計算量：O(NM × 長さ)

## 間違えやすいところ

- `zip` は短い方に合わせて止まるので、長さの比較が必要です。

## 覚えておきたいこと

条件に合うものを**リストに集め、個数で判断**する。

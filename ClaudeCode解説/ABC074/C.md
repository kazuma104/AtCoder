# ABC074 C - Sugar Water

[問題ページ](https://atcoder.jp/contests/abc074/tasks/arc083_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全探索**

## 問題の要約

水を 100A g か 100B g、砂糖を C g か D g ずつ、何回でも入れられます。水 100 g あたり砂糖は E g まで溶けます。全体が F g 以下で、溶け残りがないとき、一番濃い砂糖水の全体の重さと砂糖の重さを求めてください。

- F ≤ 3000

## 考え方

F が最大3000なので、入れる量の種類は少しです。

1. **作れる水の量**（100A と 100B の組み合わせ）を全部求める
2. **作れる砂糖の量**（C と D の組み合わせ）を全部求める
3. 全部の組について、条件を満たすか確認し、濃度が最大のものを選ぶ

水は最大30種類ほど、砂糖は最大3000種類ほどなので、十分間に合います。

### 濃度の比べ方

濃度は `砂糖 ÷ 全体` です。小数の誤差を避けるため、掛け算で比べます。

```
s1/w1 > s2/w2  ⇔  s1 × w2 > s2 × w1
```

最初の答えは「水だけ（100A g、砂糖 0 g）」にしておきます。

## 小さい例で確認

入力
```text
1 2 10 20 15 200
```

出力
```text
110 10
```

水100gに砂糖10gを入れると110gです。15gまでしか溶けないので、20gは入れられません。

## コード

```python
A, B, C, D, E, F = map(int, input().split())


def amounts(p, q, limit):
    # p と q を何回か足して作れる、limit 以下の量
    result = set()
    for x in range(0, limit + 1, p):
        for y in range(x, limit + 1, q):
            result.add(y)
    return result


waters = amounts(100 * A, 100 * B, F)
sugars = amounts(C, D, F)

best_total, best_sugar = 100 * A, 0
for water in waters:
    if water == 0:
        continue
    limit = min(F - water, water // 100 * E)  # 入れられる砂糖の上限
    for sugar in sugars:
        if sugar <= limit:
            total = water + sugar
            if sugar * best_total > best_sugar * total:
                best_total, best_sugar = total, sugar
print(best_total, best_sugar)
```

計算量：O(水の種類 × 砂糖の種類)

## 間違えやすいところ

- 砂糖を入れられないこともあります。そのときは水だけを答えるので、最初の値を 0 0 にしてはいけません。

## 覚えておきたいこと

小数の比較は、**掛け算に直して整数で**比べる。

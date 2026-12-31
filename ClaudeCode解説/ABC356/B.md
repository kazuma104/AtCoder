# ABC356 B - Nutrients

[問題ページ](https://atcoder.jp/contests/abc356/tasks/abc356_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：栄養素ごとの合計**

## 問題の要約

M 種類の栄養素の目標 A_j と、N 品の食品に含まれる量 X_(i,j) があります。全部の栄養素で、合計が目標以上なら `Yes`、違えば `No` を出力してください。

## 考え方

栄養素ごとに合計を計算し、全部が目標以上かを調べます。`zip(*X)` で、栄養素ごとの列が取り出せます。

## 小さい例で確認

入力
```text
2 3
10 20 30
20 0 10
0 100 100
```

出力
```text
Yes
```

合計は 20, 100, 110 です。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
X = [list(map(int, input().split())) for _ in range(N)]
total = [sum(col) for col in zip(*X)]
print("Yes" if all(t >= a for t, a in zip(total, A)) else "No")
```

計算量：O(NM)

## 間違えやすいところ

- 食品ごとではなく、栄養素ごとに足します。

## 覚えておきたいこと

縦の合計は `zip(*X)`。

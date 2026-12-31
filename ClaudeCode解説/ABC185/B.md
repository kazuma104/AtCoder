# ABC185 B - Smartphone Addiction

[問題ページ](https://atcoder.jp/contests/abc185/tasks/abc185_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：できごとの間をまとめて計算する**

## 問題の要約

容量 N の電池が満タンで、外では 1 分に 1 減り、カフェ（時刻 A_i〜B_i、M 回）では 1 分に 1 増えます（N まで）。時刻 T に帰るまでに、残りが 0 にならなければ `Yes`、なるなら `No` を出力してください。

- N, T ≤ 10^9、M ≤ 1000

## 考え方

1 分ずつ計算すると 10^9 回で間に合いません。カフェに入る時刻と出る時刻だけを見て、間をまとめて計算します。

1. カフェに着くまで：`A − 前の時刻` だけ減る。0 以下になったら `No`
2. カフェにいる間：`B − A` だけ増える。N をこえたら N

最後に、帰るまでの `T − 最後の B` も減らして調べます。

## 小さい例で確認

入力
```text
10 2 20
9 11
13 17
```

出力
```text
Yes
```

10 → 1 → 3 → 1 → 5 → 2 です。

## コード

```python
N, M, T = map(int, input().split())
now = N
last = 0
ok = True
for _ in range(M):
    A, B = map(int, input().split())
    now -= A - last
    if now <= 0:
        ok = False
    now = min(N, now + B - A)
    last = B
now -= T - last
if now <= 0:
    ok = False
print("Yes" if ok else "No")
```

計算量：O(M)

## 間違えやすいところ

- 最後の、カフェから家までの分を忘れやすいです。

## 覚えておきたいこと

長い時間の計算は、**変化がある時刻の間をまとめる**。

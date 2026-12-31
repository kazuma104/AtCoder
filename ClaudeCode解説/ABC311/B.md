# ABC311 B - Vacation Together

[問題ページ](https://atcoder.jp/contests/abc311/tasks/abc311_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全員が暇な日の続き**

## 問題の要約

N 人の D 日間の予定（`o` が暇）があります。全員が暇な日が、最大で何日続くか求めてください。

- N, D ≤ 100

## 考え方

日ごとに、全員が `o` かを調べます。`zip(*S)` で、日ごとの文字の集まりが取り出せます。

続いた日数を、暇なら 1 増やし、違えば 0 にもどして、最大を覚えます。

## 小さい例で確認

入力
```text
3 5
xooox
oooxx
oooxo
```

出力
```text
2
```

2 日目と 3 日目です。

## コード

```python
N, D = map(int, input().split())
S = [input() for _ in range(N)]
best = 0
run = 0
for day in zip(*S):
    run = run + 1 if "x" not in day else 0
    best = max(best, run)
print(best)
```

計算量：O(ND)

## 間違えやすいところ

- 人ごとの続きの長さを調べるのではありません。

## 覚えておきたいこと

「続いた長さの最大」は、**増やすか 0 にもどす**。

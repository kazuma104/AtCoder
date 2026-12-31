# ABC314 B - Roulette

[問題ページ](https://atcoder.jp/contests/abc314/tasks/abc314_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：少ない賭け方の人を選ぶ**

## 問題の要約

N 人がルーレットの目に賭けました（人 i は C_i 個の目）。出た目 X に賭けた人のうち、賭けた目の個数が一番少ない人を全員、番号の小さい順に出力してください。1 行目は人数です。

## 考え方

1. X に賭けた人を集める
2. その中で、賭けた個数の最小を求める
3. 個数が最小の人だけを残す

だれも X に賭けていないときは、0 と空の行を出力します。

## 小さい例で確認

入力
```text
4
3
7 19 20
4
4 19 24 0
2
26 10
3
19 31 24
19
```

出力
```text
2
1 4
```

19 に賭けた 1, 2, 4 のうち、3 個なのは 1 と 4 です。

## コード

```python
N = int(input())
bets = []
for _ in range(N):
    C = int(input())
    bets.append(set(map(int, input().split())))
X = int(input())
hit = [i for i in range(N) if X in bets[i]]
m = min((len(bets[i]) for i in hit), default=0)
ans = [i + 1 for i in hit if len(bets[i]) == m]
print(len(ans))
print(*ans)
```

計算量：O(賭けた個数の合計)

## 間違えやすいところ

- 空のリストに `min` を使うとエラーになります。`default` を書いておくと安心です。

## 覚えておきたいこと

選ぶ条件が 2 段階なら、**順に絞る**。

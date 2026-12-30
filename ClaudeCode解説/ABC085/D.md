# ABC085 D - Katana Thrower

[問題ページ](https://atcoder.jp/contests/abc085/tasks/abc085_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：貪欲法**

## 問題の要約

N 本の刀があり、振ると a_i、投げると b_i のダメージを与えます（投げた刀はもう使えません）。H 以上のダメージを与える最小の回数を求めてください。

- N ≤ 10^5、H ≤ 10^9

## 考え方

- **振る**：何度でもできるので、a が最大の刀だけを振ればよい
- **投げる**：1本につき1回だけ。a の最大値より b が大きい刀だけ、投げる価値がある

ダメージの大きい順に使うのが最善なので、

1. `b > (a の最大)` の刀を、b の大きい順に投げる
2. まだ残っていれば、a が最大の刀を振り続ける

a が最大の刀も投げてよいのか、と心配になりますが、順番は自由です。先に必要な回数だけ振って、最後に投げればよいので問題ありません。

## 小さい例で確認

入力
```text
2 20
3 5
2 9
```

出力
```text
4
```

投げて 9 と 5 で合計14。残り6を、3のダメージで2回振り、合計4回です。

## コード

```python
import sys
input = sys.stdin.readline

N, H = map(int, input().split())
swords = [tuple(map(int, input().split())) for _ in range(N)]

swing = max(a for a, b in swords)  # 振るときの最大ダメージ
throws = sorted((b for a, b in swords if b > swing), reverse=True)

count = 0
for b in throws:
    if H <= 0:
        break
    H -= b
    count += 1
if H > 0:
    count += (H + swing - 1) // swing  # 切り上げ
print(count)
```

計算量：O(N log N)

## 間違えやすいところ

- 残りを1回ずつ振ると、最大 10^9 回かかります。割り算で求めます。

## 覚えておきたいこと

順番が自由なら、**効果の大きいものから**使う。

# ABC188 D - Snuke Prime

[問題ページ](https://atcoder.jp/contests/abc188/tasks/abc188_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：イベントを日付順に**

## 問題の要約

N 個のサービスを、それぞれ a_i 日目から b_i 日目まで、1日 c_i 円で使います。1日 C 円のプランに入れば、その日は全部使い放題です。支払う合計の最小値を求めてください。

- N ≤ 2×10^5、日付 ≤ 10^9

## 考え方

プランは毎日自由に入ったりやめたりできるので、**1日ごとに**「使うサービスの合計」と「C 円」の安い方を選べばよいです。

日付は 10^9 まであるので、1日ずつは計算できません。でも、合計が変わるのは、サービスが始まる日と終わった次の日だけです。

- a_i 日目に `+c_i`
- b_i + 1 日目に `−c_i`

この変化を日付順に並べ、変化と変化の間は「1日の料金 × 日数」でまとめて計算します。

## 小さい例で確認

入力
```text
2 6
1 2 4
2 2 4
```

出力
```text
10
```

1日目は4円、2日目は8円の代わりに6円で、合計10円です。

## コード

```python
import sys
input = sys.stdin.readline

N, C = map(int, input().split())
events = []
for _ in range(N):
    a, b, c = map(int, input().split())
    events.append((a, c))
    events.append((b + 1, -c))
events.sort()

ans = 0
now = 0  # 1日の料金の合計
day = 0
for d, change in events:
    ans += min(now, C) * (d - day)
    now += change
    day = d
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 終わりの日も使うので、減らすのは b_i ではなく b_i + 1 日目です。

## 覚えておきたいこと

日付が大きいときは、**変化のある日だけ**を並べて計算する。

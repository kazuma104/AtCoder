# ABC221 D - Online games

[問題ページ](https://atcoder.jp/contests/abc221/tasks/abc221_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変化のある日だけ見る**

## 問題の要約

N 人が、それぞれ A_i 日目から B_i 日間続けてログインしました。ちょうど k 人がログインしていた日数を、k = 1〜N について答えてください。

- N ≤ 2×10^5、日付 ≤ 2×10^9

## 考え方

ログインしている人数が変わるのは、誰かが始める日と、終わった次の日だけです。

- A_i 日目：+1 人
- A_i + B_i 日目：−1 人

これらを日付順に並べ、変化と変化の間の日数を、そのときの人数の所に足します。

## 小さい例で確認

入力
```text
2
1 2
2 3
```

出力
```text
3 1
```

1人だけの日は 1, 3, 4 日目の3日、2人の日は2日目だけです。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
events = []
for _ in range(N):
    a, b = map(int, input().split())
    events.append((a, 1))
    events.append((a + b, -1))
events.sort()

days = [0] * (N + 1)
people = 0
last = 0
for day, change in events:
    days[people] += day - last
    people += change
    last = day
print(*days[1:])
```

計算量：O(N log N)

## 間違えやすいところ

- 最後にログインしたのは A+B−1 日目なので、減るのは A+B 日目です。

## 覚えておきたいこと

日付が大きいときは、**変化のある日だけ**を並べる。

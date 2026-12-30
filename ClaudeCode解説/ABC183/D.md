# ABC183 D - Water Heater

[問題ページ](https://atcoder.jp/contests/abc183/tasks/abc183_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：いもす法**

## 問題の要約

毎分 W リットルのお湯を出せる給湯器があります。N 人が、時刻 S_i から T_i まで毎分 P_i リットル使います。全員に足りるか判定してください。

- N, 時刻 ≤ 2×10^5

## 考え方

時刻ごとに、使われる量の合計が分かれば、W 以下かどうかを調べるだけです。

1人ずつ全部の時刻に足すと遅いので、**増える所と減る所だけ**を記録します。

- 時刻 S に `+P`
- 時刻 T に `−P`

最後に左から足していくと、各時刻の合計になります。これを「いもす法」といいます。

## 小さい例で確認

入力
```text
2 10
0 3 6
3 5 7
```

出力
```text
Yes
```

時刻3で1人目が終わるので、重なりません。

## コード

```python
import sys
input = sys.stdin.readline

N, W = map(int, input().split())
diff = [0] * (2 * 10**5 + 1)
for _ in range(N):
    s, t, p = map(int, input().split())
    diff[s] += p
    diff[t] -= p

now = 0
answer = "Yes"
for d in diff:
    now += d
    if now > W:
        answer = "No"
print(answer)
```

計算量：O(N + 時刻)

## 間違えやすいところ

- 時刻 T ちょうどは使わないので、引くのは T+1 ではなく T です。

## 覚えておきたいこと

区間への足し算は、**始まりで足し、終わりで引く**。

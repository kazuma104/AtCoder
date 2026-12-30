# ABC139 E - League

[問題ページ](https://atcoder.jp/contests/abc139/tasks/abc139_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変わった所だけ調べるシミュレーション**

## 問題の要約

N 人が総当たり戦をします。選手ごとに対戦する順番が決まっていて、1人1日1試合までです。全部終わる最小の日数を求めてください（無理なら −1）。

- N ≤ 1000

## 考え方

「お互いの次の相手になっている」2人は、すぐに試合をするのが最善です。待っても得はありません。

毎日、全員を調べると、最悪で50万日 × 1000人になって間に合いません。そこで、**前の日に試合をした人だけ**を調べます。新しく試合ができるようになるのは、どちらかの「次の相手」が変わったときだけだからです。

試合は全部で約50万なので、調べる回数は約100万回で済みます。

## 小さい例で確認

入力
```text
3
2 3
1 3
1 2
```

出力
```text
3
```

1日目に 1-2、2日目に 1-3、3日目に 2-3 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
A = [[int(x) - 1 for x in input().split()] for _ in range(N)]

position = [0] * N  # 次は何番目の相手か
check = list(range(N))  # 今日調べる人
days = 0
played = 0
while check:
    today = []
    used = set()
    for i in check:
        if i in used or position[i] == N - 1:
            continue
        j = A[i][position[i]]
        if position[j] < N - 1 and A[j][position[j]] == i:
            today += [i, j]
            used.add(i)
            used.add(j)
    for i in today:  # 全部決まってから進める
        position[i] += 1
    if today:
        days += 1
        played += len(today) // 2
    check = today
print(days if played == N * (N - 1) // 2 else -1)
```

計算量：O(N²)

## 間違えやすいところ

- 試合が決まるたびに `position` を進めると、同じ日に2試合してしまいます。

## 覚えておきたいこと

シミュレーションが遅いときは、**変化があった所だけ**調べる。

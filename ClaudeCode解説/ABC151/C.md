# ABC151 C - Welcome to AtCoder

[問題ページ](https://atcoder.jp/contests/abc151/tasks/abc151_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：問題ごとに状態を持つ**

## 問題の要約

コンテストの提出の記録があります。正解した問題の数と、ペナルティ（正解した問題で、最初の AC より前の WA の合計）を求めてください。

- N, M ≤ 10^5

## 考え方

問題ごとに、「もう AC したか」と「WA の数」を持っておき、記録を順番に見ます。

- WA のとき：まだ AC していなければ、WA の数を +1
- AC のとき：初めての AC なら、正解数を +1 し、その問題の WA の数をペナルティに足す

## 小さい例で確認

入力
```text
2 4
1 WA
1 AC
2 WA
1 WA
```

出力
```text
1 1
```

問題1は WA 1回の後に AC。問題2は AC していないので、ペナルティに入りません。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
solved = [False] * (N + 1)
wrong = [0] * (N + 1)
correct = penalty = 0
for _ in range(M):
    p, result = input().split()
    p = int(p)
    if solved[p]:
        continue
    if result == "AC":
        solved[p] = True
        correct += 1
        penalty += wrong[p]
    else:
        wrong[p] += 1
print(correct, penalty)
```

計算量：O(N + M)

## 間違えやすいところ

- AC していない問題の WA と、AC の後の WA は数えません。

## 覚えておきたいこと

記録を順に処理するときは、**種類ごとの状態**を持つ。

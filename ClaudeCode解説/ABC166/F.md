# ABC166 F - Three Variables Game

[問題ページ](https://atcoder.jp/contests/abc166/tasks/abc166_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つ先まで見る**

## 問題の要約

A, B, C の3つの数があります。N 回、指定された2つの片方に +1、もう片方に −1 します。どの時点でもマイナスにならない選び方を1つ答えてください。

- N ≤ 10^5

## 考え方

指定された2つを x, y とします。

- 両方とも 0 → どうやっても不可能
- **小さい方に +1、大きい方に −1** するのが基本です。0 になるのをできるだけ避けられます。

### 同じ数のとき

x と y が同じときは、どちらを増やすかが大事になります。特に、どちらも 1 で残りの1つが 0 のとき、間違えると次に両方 0 になってしまいます。

そこで**次の指定**を見て、次にも使う方を +1 します。次の指定が今と全く同じなら、どちらでも構いません。次の指定が違うなら、2つのうちちょうど1つが次にも使われます。

## 小さい例で確認

入力
```text
2 1 1 0
AB
AC
```

出力
```text
Yes
A
C
```

次に A を使うので、A を増やして (2,0,0)。次に C を増やして (1,0,1) です。

## コード

```python
import sys
input = sys.stdin.readline

N, a, b, c = map(int, input().split())
value = {"A": a, "B": b, "C": c}
S = [input().strip() for _ in range(N)]

answer = []
for i in range(N):
    x, y = S[i]
    if value[x] == value[y] == 0:
        answer = None
        break
    if value[x] > value[y]:
        x, y = y, x  # x を小さい方にする
    elif value[x] == value[y] and i + 1 < N and y in S[i + 1]:
        x, y = y, x  # 次にも使う方を増やす
    value[x] += 1
    value[y] -= 1
    answer.append(x)

if answer is None:
    print("No")
else:
    print("Yes")
    print("\n".join(answer))
```

計算量：O(N)

## 間違えやすいところ

- 答えは何通りもあり、条件を満たせばどれでも正解です。

## 覚えておきたいこと

貪欲に選べないときは、**1つ先**だけ見ると足りることがある。

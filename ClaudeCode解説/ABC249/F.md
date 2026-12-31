# ABC249 F - Ignore Operations

[問題ページ](https://atcoder.jp/contests/abc249/tasks/abc249_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろから見て、無視する「代入」を決める**

## 問題の要約

x = 0 から始めて、「x を y にする」「x に y を足す」操作が N 個並んでいます。K 個まで無視できるとき、最後の x の最大値を求めてください。

- N ≤ 2×10^5

## 考え方

「x を y にする」操作があると、それより前は全部関係なくなります。そこで、「**最後に行う代入はどれか**」を決めて考えます。これより後ろの代入は、全部無視しなければなりません。

後ろから順に見ていき、次を覚えておきます。

- `total` = 足す操作のうち、無視しないものの合計
- 無視することにした、マイナスの足し算（ヒープ）
- 残りの無視できる回数 `K`

操作が、

- 足す（プラス）→ total に足す
- 足す（マイナス）→ ヒープに入れる。個数が K を超えたら、**一番損の小さいもの**を無視するのをやめて、total に足す
- 代入 y → 答えの候補は `y + total`。その後、この代入を無視して先へ進むために K を1減らす（K がもうなければ終わり）。ヒープが K を超えたら、同じように1つ戻す

最初の x = 0 も、一番前にある「0 にする」代入と考えます。

## 小さい例で確認

入力
```text
4 1
2 5
1 3
2 -4
2 2
```

出力
```text
5
```

−4 を無視すると 3 + 2 = 5 です。代入を無視すると 5 − 4 + 2 = 3 です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, K = map(int, input().split())
operations = [(1, 0)] + [tuple(map(int, input().split())) for _ in range(N)]
best = -10**18
total = 0
ignored = []  # 無視する足し算。損の小さい（0 に近い）ものから取り出す
for t, y in reversed(operations):
    if t == 1:
        best = max(best, y + total)
        K -= 1  # この代入を無視して、先へ進む
        if K < 0:
            break
    elif y >= 0:
        total += y
    else:
        heappush(ignored, -y)
    if len(ignored) > K:
        total -= heappop(ignored)
print(best)
```

計算量：O(N log N)

## 間違えやすいところ

- 代入を無視して進むときは、使える回数が減るので、無視していた足し算を1つ戻すことがあります。

## 覚えておきたいこと

「どれを最後に使うか」で場合分けし、**後ろから見てヒープ**で一番良い選び方を保つ。

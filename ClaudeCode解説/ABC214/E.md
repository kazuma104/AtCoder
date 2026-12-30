# ABC214 E - Packing Under Range Regulations

[問題ページ](https://atcoder.jp/contests/abc214/tasks/abc214_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：期限の早いものから入れる**

## 問題の要約

N 個のボールを、番号の付いた箱に1個ずつ入れます。ボール i は、L_i 〜 R_i の箱にしか入りません。全部入れられるか判定してください。

- N の合計 ≤ 2×10^5

## 考え方

箱を小さい番号から順に見ます。その箱に入れられるボール（L が箱の番号以下）の中では、**R が一番小さいもの**を入れるのが最善です。R の大きいものは、後の箱でも入れられるからです。

- 入れられるボールの R を**ヒープ**に入れておく
- 箱 x に、R が最小のボールを入れる。R < x なら、もう間に合わないので `No`
- 入れられるボールがなければ、次のボールの L まで箱の番号を飛ばす

## 小さい例で確認

入力
```text
1
3
1 2
2 3
3 3
```

出力
```text
Yes
```

1, 2, 3 の順に入ります。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

for _ in range(int(input())):
    N = int(input())
    balls = sorted(tuple(map(int, input().split())) for _ in range(N))
    heap = []  # 今入れられるボールの R
    x = 0  # 箱の番号
    i = 0
    answer = "Yes"
    while i < N or heap:
        if not heap:
            x = max(x, balls[i][0])  # 次のボールまで飛ばす
        while i < N and balls[i][0] <= x:
            heappush(heap, balls[i][1])
            i += 1
        if heappop(heap) < x:
            answer = "No"
            break
        x += 1
    print(answer)
```

計算量：O(N log N)

## 間違えやすいところ

- R の順に並べて、できるだけ小さい箱に入れる方法は、L が後のボールの邪魔をして失敗することがあります。

## 覚えておきたいこと

範囲に1つずつ入れる問題は、**入れられるものの中で期限が一番早いもの**を選ぶ。

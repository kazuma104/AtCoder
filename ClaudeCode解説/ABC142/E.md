# ABC142 E - Get Everything

[問題ページ](https://atcoder.jp/contests/abc142/tasks/abc142_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ビットDP**

## 問題の要約

N 個の宝箱と M 本の鍵があります。鍵ごとに、値段と、開けられる宝箱が決まっています。全部の宝箱を開ける最小の費用を求めてください。

- N ≤ 12、M ≤ 1000

## 考え方

宝箱の「開いている・いない」は `2^12 = 4096` 通りしかありません。

`dp[状態]` を「その状態にする最小の費用」とします。鍵を1本ずつ見て、買った場合の新しい状態は、2進数の OR で求まります。

```
dp[状態 | 鍵] = min(今の値, dp[状態] + 値段)
```

計算は `4096 × 1000` = 約400万回です。

## 小さい例で確認

入力
```text
2 2
10 1
1
15 2
1 2
```

出力
```text
15
```

2本目の鍵だけで両方開きます。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
INF = float("inf")
dp = [INF] * (1 << N)
dp[0] = 0
for _ in range(M):
    a, b = map(int, input().split())
    key = sum(1 << (int(c) - 1) for c in input().split())
    for state in range(1 << N):
        if dp[state] + a < dp[state | key]:
            dp[state | key] = dp[state] + a
print(dp[-1] if dp[-1] != INF else -1)
```

計算量：O(2^N × M)

## 間違えやすいところ

- 同じ鍵を2回買っても状態は変わらないので、更新の順番は気にしなくて大丈夫です。

## 覚えておきたいこと

数が12個ほどなら、**開いている・いないの組を2進数で**持つ。

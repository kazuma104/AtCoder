# ABC314 G - Amulets

[問題ページ](https://atcoder.jp/contests/abc314/tasks/abc314_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：何匹目まで進むのに、お守りがいくつ必要か**

## 問題の要約

N 体のモンスター（攻撃力 A_i、タイプ B_i）と順に戦います。お守り t を持っていると、タイプ t から攻撃されません。体力 H が 0 以下になると終わります。K = 0〜M 個のお守りを選ぶときの、倒せる数の最大をそれぞれ求めてください。

- N, M ≤ 3×10^5

## 考え方

逆に、「**最初の n 体を倒すのに必要なお守りの最小の個数**」を考えます。

タイプごとに、攻撃力の合計を計算します。合計の大きいタイプから順にお守りを選ぶのが最善で、お守りのないタイプの合計が H より小さければよいです。

n が増えると、必要な個数は減りません。だから、モンスターを1体ずつ加えながら、個数を増やしていけます。

### 上位 K 個を保つ

「お守りのあるタイプ（上位 K 個）」と「ないタイプ」の2つの組に分け、それぞれをヒープで持ちます。

- 1体加えたら、そのタイプの合計を増やす
- 「ない組の最大」が「ある組の最小」より大きければ、入れかえる
- 「ない組の合計」が H 以上なら、ない組の最大を、ある組に移す（K を1増やす）

古くなったヒープの中身は、出てきたときに捨てます。

最後に、K 個で倒せる数の最大は、「必要な個数が K 以下」の n の最大です。

## 小さい例で確認

入力
```text
7 3 7
2 1
5 2
3 3
2 1
6 2
9 3
1 2
```

出力
```text
1 3 7 7
```

お守りなしでは、2 + 5 = 7 で力尽きるので、倒せるのは1体目だけです。タイプ2のお守りがあれば3体倒せます。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, H = data[:3]
    damage = [0] * (M + 1)
    have = [False] * (M + 1)  # お守りがあるか
    top, rest = [], []  # 合計 * W + タイプ
    W = M + 1
    total = 0  # お守りのないタイプの合計
    K = 0
    ans = [0] * (M + 1)
    for i in range(N):
        a, b = data[3 + 2 * i], data[4 + 2 * i]
        damage[b] += a
        if have[b]:
            heappush(top, damage[b] * W + b)
        else:
            total += a
            heappush(rest, -(damage[b] * W + b))
        while True:
            # 古いものを捨てる
            while top and (not have[top[0] % W] or damage[top[0] % W] != top[0] // W):
                heappop(top)
            while rest and (have[-rest[0] % W] or damage[-rest[0] % W] != -rest[0] // W):
                heappop(rest)
            if top and rest and -rest[0] > top[0]:  # 入れかえる
                x, y = heappop(top), -heappop(rest)
                have[x % W], have[y % W] = False, True
                heappush(top, y)
                heappush(rest, -x)
                total += x // W - y // W
            elif total >= H:  # お守りを増やす
                y = -heappop(rest)
                have[y % W] = True
                heappush(top, y)
                total -= y // W
                K += 1
            else:
                break
        ans[K] = i + 1
    for k in range(1, M + 1):
        ans[k] = max(ans[k], ans[k - 1])
    print(*ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 体力が 0 になっても力尽きます。合計は H より**小さく**なければなりません。

## 覚えておきたいこと

「K 個で最大どこまで」は、**「ここまで行くのに最小何個」**と逆に考える。

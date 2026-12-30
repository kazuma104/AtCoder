# ABC320 E - Somen Nagashi

[問題ページ](https://atcoder.jp/contests/abc320/tasks/abc320_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：列にいる人と、もどってくる人の2つのヒープ**

## 問題の要約

N 人が列に並び、時刻 T_i に量 W_i のそうめんが流れます。先頭の人が全部もらい、列を離れて、時刻 `T_i + S_i` に元の位置へもどります。それぞれの人がもらった量の合計を答えてください。

- N, M ≤ 2×10^5

## 考え方

2つの**ヒープ**を使います。

- `line`：今、列にいる人の番号（一番小さい番号が先頭）
- `away`：離れている人の (もどる時刻, 番号)

時刻 T_i になったら、

1. もどる時刻が T_i 以下の人を、`away` から `line` へ移す
2. `line` が空でなければ、先頭の人が W_i をもらい、`away` に入る

1回の出来事で、移動は少しずつなので、全体で O(M log N) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 5
1 1 3
2 10 100
4 100 10000
10 1000 1000000000
100 1000000000 1
```

出力
```text
101
10
1000
```

人1は時刻1に離れ、時刻4にもどってすぐ 100 をもらいます。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
line = list(range(N))
away = []
got = [0] * N
for _ in range(M):
    t, w, s = map(int, input().split())
    while away and away[0][0] <= t:
        heappush(line, heappop(away)[1])
    if line:
        i = heappop(line)
        got[i] += w
        heappush(away, (t + s, i))
print("\n".join(map(str, got)))
```

計算量：O((N + M) log N)

## 間違えやすいところ

- ちょうど時刻 T_i にもどる人も、その時刻には並んでいます。

## 覚えておきたいこと

「一番前の人」と「一番早くもどる人」は、それぞれ**ヒープ**で持つ。

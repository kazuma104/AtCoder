# ABC471 D - Chargers

[問題ページ](https://atcoder.jp/contests/abc471/tasks/abc471_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：みんな同じ速さで増えるので、差は変わらない**

## 問題の要約

充電器に、「時刻 t に、残量 w の電池を入れる」「時刻 t に、残量が一番多い電池を取り出し、その残量を答える」を Q 回行います。電池は 1 単位時間に 1 ずつ、最大 V まで充電されます。

- Q ≤ 3×10^5

## 考え方

充電の速さはどれも同じなので、2つの電池の残量の**差は変わりません**（最大になるまで）。

最大がないと考えると、時刻 t の残量は `w + (t − 入れた時刻)` です。だから、`w − 入れた時刻` を電池の値とすると、時間がたっても値は変わらず、値の大きい順が、残量の大きい順です。

最大 V をこえた電池は、どれも V です。値の大きいものから取り出せば、V のものから出るので、問題ありません。

**優先度付きキュー**から値の最大 x を取り出し、`min(V, x + t)` を答えます。

## 小さい例で確認

入力
```text
5 10
1 1 5
1 3 6
2 4
2 100
2 101
```

出力
```text
8
10
-1
```

時刻 4 には、5 + 3 = 8 と 6 + 1 = 7 です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q, V = data[0], data[1]
    heap = []
    out = []
    p = 2
    for _ in range(Q):
        if data[p] == 1:
            heappush(heap, data[p + 1] - data[p + 2])  # 符号を逆にして入れる
            p += 3
        else:
            if heap:
                out.append(min(V, data[p + 1] - heappop(heap)))
            else:
                out.append(-1)
            p += 2
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log Q)

## 間違えやすいところ

- 時間がたつたびに、全部の電池の残量を増やす必要はありません。

## 覚えておきたいこと

全部が同じように増えるものは、**増えない値（残量 − 時刻）**でくらべる。

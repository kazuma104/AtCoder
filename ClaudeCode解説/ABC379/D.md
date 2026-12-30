# ABC379 D - Home Garden

[問題ページ](https://atcoder.jp/contests/abc379/tasks/abc379_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：高さではなく、植えた時刻を覚える**

## 問題の要約

植木鉢に対して、「新しく植物を植える（高さ 0）」「T 日待つ（全部の高さが T 増える）」「高さが H 以上のものを全部収穫して、個数を答える」を Q 回行ってください。

- Q ≤ 2×10^5

## 考え方

全部の高さを毎回増やすと、時間がかかります。かわりに、**植えた時刻**を覚えます。今の時刻を now とすると、高さは `now − 植えた時刻` です。

植えた順に並べると、先に植えたものほど高いです。だから、収穫は、**先頭から順に**、高さが H 以上の間だけ取り出せばよいです（キュー、`deque`）。

1つの植物が取り出されるのは1回だけなので、全部で O(Q) です。

## 小さい例で確認

入力
```text
6
1
2 15
1
3 10
2 20
3 20
```

出力
```text
1
1
```

1つ目は高さ 15、2つ目は後で高さ 20 になって収穫されます。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline

now = 0
planted = deque()  # 植えた時刻（早い順）
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        planted.append(now)
    elif q[0] == 2:
        now += q[1]
    else:
        count = 0
        while planted and now - planted[0] >= q[1]:
            planted.popleft()
            count += 1
        print(count)
```

計算量：O(Q)

## 間違えやすいところ

- 高さを1つずつ増やすと、Q² 回になることがあります。

## 覚えておきたいこと

「全部に同じ数を足す」は、**基準の方（時刻）を動かす**。

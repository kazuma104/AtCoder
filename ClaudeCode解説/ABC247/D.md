# ABC247 D - Cylinder

[問題ページ](https://atcoder.jp/contests/abc247/tasks/abc247_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ数をまとめて持つ**

## 問題の要約

筒の右から「x のボールを c 個」入れる操作と、左から c 個取り出して合計を答える操作を、Q 回行います。

- Q ≤ 2×10^5、c ≤ 10^9

## 考え方

ボールを1個ずつ持つと、最大で 10^14 個以上になります。そこで、**「数 x が c 個」という組**にまとめて、両端から出し入れできる `deque` に入れます。

取り出すときは、左端の組を見て、

- 組の個数が、必要な数以下 → 組を全部取り出す
- 多い → 必要な分だけ取り出し、残りの個数を減らす

1回で何組も取り出すことがありますが、組は全部で Q 個以下しか入らないので、合計は O(Q) です。

## 小さい例で確認

入力
```text
3
1 2 3
1 5 2
2 4
```

出力
```text
11
```

2 が3個と 5 が1個で 11 です。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline

balls = deque()
for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        balls.append([query[1], query[2]])
    else:
        need = query[1]
        total = 0
        while need > 0:
            x, c = balls[0]
            take = min(c, need)
            total += x * take
            need -= take
            if take == c:
                balls.popleft()
            else:
                balls[0][1] -= take
        print(total)
```

計算量：O(Q)

## 間違えやすいところ

- 残った分の個数を減らすのを忘れないようにします。

## 覚えておきたいこと

同じものがたくさん続くときは、**(数, 個数) の組**でまとめて持つ。

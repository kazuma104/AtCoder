# ABC216 D - Pair of Balls

[問題ページ](https://atcoder.jp/contests/abc216/tasks/abc216_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番上にそろった色を取る**

## 問題の要約

2N 個のボール（N 色が2個ずつ）が M 本の筒に入っています。違う筒の一番上にある、同じ色の2個を取り除くことを繰り返します。全部なくせるか判定してください。

- N, M ≤ 2×10^5

## 考え方

取り除ける組があれば、いつ取り除いても損をしません。だから、**取り除けるものをどんどん取り除き**、最後に全部なくなるかを調べます。

毎回、全部の筒を見直すと遅いので、「**新しく一番上に来たボール**」だけを調べます。

- 色ごとに、「一番上に出ている筒」を覚えておく
- 新しく出た色が、すでに別の筒の一番上にもある → 2個を取り除き、その2本の筒の、次のボールを新しく調べる

ボールは 2N 個なので、調べる回数も 2N 回です。

## 小さい例で確認

入力
```text
2 2
2
1 2
2
1 2
```

出力
```text
Yes
```

1 の組、2 の組の順に取り除けます。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
tubes = []
for _ in range(M):
    input()
    tubes.append(list(map(int, input().split()))[::-1])  # 末尾が一番上

place = [-1] * (N + 1)  # 色ごとの、一番上に出ている筒
check = list(range(M))  # 一番上が新しくなった筒
removed = 0
while check:
    i = check.pop()
    if not tubes[i]:
        continue
    color = tubes[i][-1]
    if place[color] < 0:
        place[color] = i
    else:
        j = place[color]
        tubes[i].pop()
        tubes[j].pop()
        removed += 1
        check.append(i)
        check.append(j)
print("Yes" if removed == N else "No")
```

計算量：O(N + M)

## 間違えやすいところ

- 同じ筒の中の2個は、同時に一番上には来ないので、取り除けません。

## 覚えておきたいこと

「できるだけ取り除く」問題は、**新しく変わった所だけ**を調べる。

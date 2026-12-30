# ABC181 E - Transformable Teacher

[問題ページ](https://atcoder.jp/contests/abc181/tasks/abc181_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前と後ろの累積和**

## 問題の要約

N 人（奇数）の児童と先生で、2人組を作ります。先生の身長は M 個の候補から選べます。身長の差の合計の最小値を求めてください。

- N, M ≤ 2×10^5

## 考え方

身長の順に並べて、**隣同士で組む**のが最善です。

先生の身長 W が、並べた児童の i 番目の位置（自分より低い児童が i 人）に入るとします。

- i が偶数：前の i 人は隣同士で組み、先生は次の児童 H[i] と組む
- i が奇数：先生は1つ前の H[i−1] と組む

どちらの場合も、先生と組む児童の番号 p は偶数（0から数えて）で、その前の p 人と、後ろの残りの人は、それぞれ隣同士で組みます。

「前から隣同士で組んだ差の合計」と「後ろから組んだ差の合計」を先に計算しておけば、候補ごとに二分探索1回で答えが出ます。

## 小さい例で確認

入力
```text
5 3
1 2 3 4 7
1 3 8
```

出力
```text
3
```

8 を選ぶと (1,2), (3,4), (7,8) で合計3です。

## コード

```python
from bisect import bisect_left

N, M = map(int, input().split())
H = sorted(map(int, input().split()))
W = list(map(int, input().split()))

# front[k] = 前の 2k 人を隣同士で組んだ差の合計
front = [0]
for i in range(0, N - 1, 2):
    front.append(front[-1] + H[i + 1] - H[i])
# back[k] = 番号 2k の児童より後ろを、隣同士で組んだ差の合計
back = [0]
for i in range(N - 1, 0, -2):
    back.append(back[-1] + H[i] - H[i - 1])
back.reverse()

best = float("inf")
for w in W:
    k = bisect_left(H, w) // 2  # 先生は番号 2k の児童と組む
    best = min(best, front[k] + abs(H[2 * k] - w) + back[k])
print(best)
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 先生と組む相手は、一番近い児童とは限りません（前後の人数の偶奇で決まる）。

## 覚えておきたいこと

1人だけ変わるときは、**前からと後ろからの累積和**を組み合わせる。

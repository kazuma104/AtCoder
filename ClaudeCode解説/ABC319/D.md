# ABC319 D - Minimum Width

[問題ページ](https://atcoder.jp/contests/abc319/tasks/abc319_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：横幅を決めれば、行数が分かる**

## 問題の要約

N 個の単語（横幅 L_i）を、順番を変えずに、間を1ずつ空けて並べます。M 行以内に収まる、最小の横幅 W を求めてください。

- N ≤ 2×10^5

## 考え方

W を大きくすると、行数は減ることはあっても増えません。だから、「W で M 行以内に収まるか」を**二分探索**します。

W を決めたときは、前から順に、入るだけ同じ行に入れていくのが最善です。

- 入る（今の横幅 + 1 + L ≤ W）なら、続ける
- 入らなければ、次の行へ

W の最小の候補は、一番長い単語の横幅です。それより小さいと、その単語が入りません。

## 小さい例で確認

入力
```text
5 2
3 2 4 1 3
```

出力
```text
10
```

(3 2 4) で 11、(3 2)(4 1 3) で 6 と 10 です。

## コード

```python
N, M = map(int, input().split())
L = list(map(int, input().split()))


def lines(W):
    count = 1
    now = -1
    for x in L:
        now += 1 + x
        if now > W:
            count += 1
            now = x
    return count


low, high = max(L) - 1, sum(L) + N
while high - low > 1:
    W = (low + high) // 2
    if lines(W) <= M:
        high = W
    else:
        low = W
print(high)
```

計算量：O(N log(L の合計))

## 間違えやすいところ

- 二分探索の下限を 0 にすると、長い単語がはみ出しているのに気づかない W を答えてしまいます。

## 覚えておきたいこと

「〜以内に収まる最小」は**二分探索**。決めた後は、前から詰めるだけ。

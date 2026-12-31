# ABC030 C - 飛行機乗り

[問題ページ](https://atcoder.jp/contests/abc030/tasks/abc030_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：貪欲法**

## 問題の要約

空港 A と B を往復します。A→B は X 時間、B→A は Y 時間かかり、それぞれの出発時刻が与えられます。0時に A にいるとき、最大で何往復できますか。

- N, M ≤ 10^5

## 考え方

### 乗れる便のうち、一番早い便に乗る

早く着いて損をすることはありません。後の便に乗りたければ、待てばよいからです。だから、いつも**今から乗れる一番早い便**に乗ります。

### 便の探し方

出発時刻は小さい順に並んでいます。`bisect_left(a, now)` を使うと、`now` 以上で最初の便の位置がすぐ分かります。

乗れる便がなくなるまで、A→B、B→A を繰り返します。

## 小さい例で確認

入力
```text
2 3
2 3
1 7
3 4 9
```

出力
```text
2
```

1時に出発して3時に B に着き、3時の便で6時に A に戻ります。7時に出発して9時に着き、9時の便で戻ります。2往復です。

## コード

```python
from bisect import bisect_left

N, M = map(int, input().split())
X, Y = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

now = 0
count = 0
while True:
    i = bisect_left(a, now)  # now 以上で最初の便
    if i == N:
        break
    now = a[i] + X
    j = bisect_left(b, now)
    if j == M:
        break
    now = b[j] + Y
    count += 1
print(count)
```

計算量：O(N log M)

## 間違えやすいところ

- 到着と同じ時刻の便にも乗れます。`bisect_right` だと、その便を逃してしまいます。
- A→B だけで終わった場合は、往復に数えません。

## 覚えておきたいこと

「早くて損はない」なら**一番早いもの**を選ぶ。並んだ列から探すのは `bisect`。

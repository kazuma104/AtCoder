# ABC268 E - Chinese Restaurant (Three-Star Version)

[問題ページ](https://atcoder.jp/contests/abc268/tasks/abc268_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つ回したときの増え方を数える**

## 問題の要約

回転テーブルの周りに N 人がいて、人 i の前に料理 p_i があります。人 i の不満は、料理 i が置かれている場所までの距離（近い方の回り）です。テーブルを回して、不満の合計を最小にしてください。

- N ≤ 2×10^5

## 考え方

料理ごとに、「今の場所が、行くべき場所からどれだけ進んでいるか」を s（0〜N−1）とします。不満は `min(s, N − s)` です。

全部の回し方で合計を計算すると N² になります。そこで、**1つ回したときの変化**を考えます。どの料理も s が1増えるので、不満は、

- s が輪の前半なら +1
- s が輪の後半なら −1
- N が奇数で、s がちょうど真ん中（(N−1)/2）なら 0

だけ変わります。だから、「前半にいる料理の数」と「後半にいる料理の数」が分かれば、合計の変化が分かります。

最初の s ごとの個数 `count` を作り、2周分並べて**累積和**をとっておけば、r 回回した後の前半・後半の個数がすぐに求まります。

## 小さい例で確認

入力
```text
4
1 2 3 0
```

出力
```text
0
```

1回回すと、全員の料理が自分の前に来ます。

## コード

```python
N = int(input())
P = list(map(int, input().split()))
count = [0] * N
for i, p in enumerate(P):
    count[(i - p) % N] += 1  # 行くべき場所から進んでいる数
now = sum(c * min(s, N - s) for s, c in enumerate(count))
total = [0]
for c in count + count:
    total.append(total[-1] + c)

best = now
up = N // 2  # s が 0 〜 up-1 なら +1
down = (N + 1) // 2  # s が down 〜 N-1 なら -1
for r in range(N):
    # r 回回した後の s は、最初の s が (s - r) だったもの
    a = total[N - r + up] - total[N - r]
    b = total[N - r + N] - total[N - r + down]
    now += a - b
    best = min(best, now)
print(best)
```

計算量：O(N)

## 間違えやすいところ

- N が奇数のとき、`min(s, N−s)` が変わらない瞬間があります。

## 覚えておきたいこと

全部の回し方を調べるときは、**1つ動かしたときの変化**だけを計算する。

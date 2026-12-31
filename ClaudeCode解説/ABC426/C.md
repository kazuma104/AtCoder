# ABC426 C - Upgrade Required

[問題ページ](https://atcoder.jp/contests/abc426/tasks/abc426_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：古いバージョンは、一度なくなれば終わり**

## 問題の要約

バージョン 1〜N の PC が1台ずつあります。「バージョンが X 以下の PC を全部 Y にする」操作を Q 回行い、そのたびに、変えた台数を答えてください。

- N ≤ 10^6、Q ≤ 2×10^5、X < Y

## 考え方

バージョンごとの台数 `count` を持ちます。

操作の後、X 以下の PC は1台もなくなります。Y > X なので、その後も増えることはありません。だから、「今までに空になったのはどこまでか」を覚えておき、次の操作では、その**続きから** X までだけを見ればよいです。

どのバージョンも1回しか見ないので、全体で O(N + Q) です。

## 小さい例で確認

入力
```text
8 5
2 6
3 5
1 7
5 7
7 8
```

出力
```text
2
1
0
3
7
```

4 回目は、バージョン 4 の1台と 5 の2台を変えます。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
count = [1] * (N + 1)
now = 1  # now より小さいバージョンは、もう空
for _ in range(Q):
    x, y = map(int, input().split())
    moved = 0
    while now <= x:
        moved += count[now]
        now += 1
    count[y] += moved
    print(moved)
```

計算量：O(N + Q)

## 間違えやすいところ

- 毎回 1 から見ると、`N × Q` 回になります。

## 覚えておきたいこと

一度空になったら増えないものは、**どこまで見たかを覚えて**続きから見る。

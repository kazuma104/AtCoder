# ABC131 D - Megalomania

[問題ページ](https://atcoder.jp/contests/abc131/tasks/abc131_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：〆切の早い順**

## 問題の要約

N 件の仕事があり、仕事 i は A_i 時間かかり、時刻 B_i までに終わらせる必要があります。全部間に合うか判定してください。

- N ≤ 2×10^5

## 考え方

**〆切の早い順**に行うのが最善です。

理由は次のとおりです。隣り合う2つの仕事で、〆切の遅い方を先にしているとします。順番を入れ替えても、2つが終わる時刻は同じです。〆切の早い仕事は前より早く終わり、遅い仕事が終わる時刻は、前に早い仕事が終わっていた時刻と同じなので、〆切に間に合います。

だから、〆切の順に並べて、終わる時刻を確認するだけです。

## 小さい例で確認

入力
```text
3
2 4
1 9
4 6
```

出力
```text
Yes
```

〆切順に 2, 6, 7 の時刻に終わり、4, 6, 9 に間に合います。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
jobs = [tuple(map(int, input().split())) for _ in range(N)]
jobs.sort(key=lambda job: job[1])

now = 0
ok = True
for a, b in jobs:
    now += a
    if now > b:
        ok = False
print("Yes" if ok else "No")
```

計算量：O(N log N)

## 間違えやすいところ

- かかる時間の短い順ではありません。

## 覚えておきたいこと

〆切のある仕事は、**〆切の早い順**。

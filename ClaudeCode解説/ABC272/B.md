# ABC272 B - Everyone is Friends

[問題ページ](https://atcoder.jp/contests/abc272/tasks/abc272_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：会った組に印をつける**

## 問題の要約

N 人が参加する舞踏会が M 回あり、それぞれの参加者が分かっています。どの 2 人も 1 回以上同じ舞踏会に出たなら `Yes`、違えば `No` を出力してください。

- N, M ≤ 100

## 考え方

舞踏会ごとに、参加者の全部の組 (a, b) を集合に入れます。計算は多くても 50 万回くらいです。

最後に、組の個数が `N (N − 1) ÷ 2`（全部の組の数）と同じかを調べます。

## 小さい例で確認

入力
```text
3 3
2 1 2
2 2 3
2 1 3
```

出力
```text
Yes
```

3 つの組が全部あります。

## コード

```python
from itertools import combinations

N, M = map(int, input().split())
met = set()
for _ in range(M):
    x = list(map(int, input().split()))[1:]
    met |= set(combinations(x, 2))
print("Yes" if len(met) == N * (N - 1) // 2 else "No")
```

計算量：O(M N²)

## 間違えやすいところ

- 行の先頭は人数なので、参加者に入れません。

## 覚えておきたいこと

参加者は小さい順に与えられるので、組の順番は**いつも同じ**になる。

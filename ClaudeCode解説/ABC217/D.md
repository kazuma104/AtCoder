# ABC217 D - Cutting Woods

[問題ページ](https://atcoder.jp/contests/abc217/tasks/abc217_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：切った場所を並べておく**

## 問題の要約

長さ L の木材に、「x の所で切る」「x を含む木材の長さを答える」という操作を行います。

- L ≤ 10^9、Q ≤ 2×10^5

## 考え方

切った場所を、**小さい順に並べたリスト**で持っておきます。両端の 0 と L も入れておきます。

x を含む木材の長さは、「x より大きい最小の場所」−「x より小さい最大の場所」です。**二分探索**でこの2つがすぐに見つかります。

切るときは、`insort` を使って、並んだ順番のまま x を入れます。リストの途中に入れるのは O(N) ですが、中身をずらすだけのとても速い処理なので、20万回でも間に合います。

## 小さい例で確認

入力
```text
5 3
2 2
1 3
2 2
```

出力
```text
5
3
```

3 で切った後、2 を含むのは 0〜3 の部分です。

## コード

```python
import sys
from bisect import bisect, insort
input = sys.stdin.readline

L, Q = map(int, input().split())
cuts = [0, L]
for _ in range(Q):
    c, x = map(int, input().split())
    if c == 1:
        insort(cuts, x)
    else:
        i = bisect(cuts, x)
        print(cuts[i] - cuts[i - 1])
```

計算量：O(Q log Q)（＋リストをずらす時間）

## 間違えやすいところ

- 両端を入れておかないと、端の木材で場合分けが必要になります。

## 覚えておきたいこと

「すぐ隣の値」を何度も探すなら、**並べたままのリストと二分探索**。

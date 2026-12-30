# ABC260 D - Draw Your Cards

[問題ページ](https://atcoder.jp/contests/abc260/tasks/abc260_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：山の一番上の数を、小さい順に持つ**

## 問題の要約

カードを順に引き、X を引いたら、場の山の一番上が X 以上のもののうち最小のものに重ねます（なければ新しい山）。K 枚になった山は食べます。それぞれのカードが何ターン目に食べられるかを答えてください。

- N ≤ 2×10^5

## 考え方

場の山の「一番上の数」を、小さい順のリスト `tops` に入れておきます。

X 以上で最小の場所は、**二分探索**で見つかります。重ねると一番上が X に変わりますが、`tops` の同じ場所を X に書きかえるだけで、**小さい順のまま**です（1つ前の数は X より小さいため）。

それぞれのカードについて、

- `below[x]` = すぐ下のカード
- `height[x]` = x が一番上のときの枚数

を覚えておけば、K 枚になったときに、下へたどって全部のカードにターン数を書けます。1枚は1回しか食べられないので、たどるのは合計 N 回です。

## 小さい例で確認

入力
```text
5 2
3 5 2 1 4
```

出力
```text
4
3
3
-1
4
```

3 の上に 2 が乗って食べられます（3ターン目）。5 の上に 1 が乗って食べられます（4ターン目）。4 は残ります。

## コード

```python
from bisect import bisect_left

N, K = map(int, input().split())
P = list(map(int, input().split()))
tops = []  # 山の一番上の数（小さい順）
below = [0] * (N + 1)
height = [0] * (N + 1)
ans = [-1] * (N + 1)
for turn, x in enumerate(P, 1):
    i = bisect_left(tops, x)
    if i < len(tops):
        below[x] = tops[i]
        height[x] = height[tops[i]] + 1
        tops[i] = x
    else:
        height[x] = 1
        tops.append(x)
    if height[x] == K:
        del tops[i]
        while x > 0:  # 下へたどる
            ans[x] = turn
            x = below[x]
print("\n".join(map(str, ans[1:])))
```

計算量：O(N log N)（リストの途中の削除は速いので間に合う）

## 間違えやすいところ

- K = 1 のときは、引いたカードをすぐに食べます。

## 覚えておきたいこと

**小さい順のリストの一部だけを書きかえる**なら、順番がくずれないことがある。

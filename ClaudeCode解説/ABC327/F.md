# ABC327 F - Apples

[問題ページ](https://atcoder.jp/contests/abc327/tasks/abc327_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：りんごを、カゴの左端の範囲に置きかえる**

## 問題の要約

時刻 T_i に座標 X_i へ落ちるりんごが N 個あります。長さ W のカゴを、時間 D だけ置いておけます。取れるりんごの最大の個数を求めてください。

- N, D, W, 座標, 時刻 ≤ 2×10^5

## 考え方

平面の点（時刻、座標）を、`D × W` の長方形で囲んで、一番多く入れる問題です。

カゴの左端を L とします。座標 X のりんごが入るのは、`X − W + 1 ≤ L ≤ X` のときです。

時刻を順に進めながら、「今の時間の範囲（長さ D）に入っているりんご」について、L ごとの個数を持ちます。

- りんごが範囲に入る：L の区間 `[X − W + 1, X]` に +1
- 範囲から出る：同じ区間に −1
- 全体の最大値を見る

これは、「区間に足す」「全体の最大」ができる**セグメント木**で計算できます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
8 4 3
1 1
3 4
6 2
5 3
3 2
2 5
6 5
2 2
```

出力
```text
4
```

例えば、時刻 2〜5、座標 2〜4 の範囲に (3, 4), (5, 3), (3, 2), (2, 2) の4個が入ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, D, W = data[:3]
    apples = sorted(zip(data[3::2], data[4::2]))
    size = 1
    while size < 200001:
        size *= 2
    extra = [0] * (2 * size)  # その区間全体に足した数
    best = [0] * (2 * size)  # 区間の中の最大（自分に足した分を含む）

    def add(l, r, x):  # [l, r)
        l += size
        r += size
        a, b = l, r - 1
        while l < r:
            if l & 1:
                extra[l] += x
                best[l] += x
                l += 1
            if r & 1:
                r -= 1
                extra[r] += x
                best[r] += x
            l >>= 1
            r >>= 1
        a >>= 1
        b >>= 1
        while a:
            p, q = best[2 * a], best[2 * a + 1]
            best[a] = (p if p > q else q) + extra[a]
            if a != b:
                p, q = best[2 * b], best[2 * b + 1]
                best[b] = (p if p > q else q) + extra[b]
            a >>= 1
            b >>= 1

    ans = 0
    old = 0
    for i, (t, x) in enumerate(apples):
        while apples[old][0] <= t - D:
            y = apples[old][1]
            add(max(1, y - W + 1), y + 1, -1)
            old += 1
        add(max(1, x - W + 1), x + 1, 1)
        if best[1] > ans:
            ans = best[1]
    print(ans)


main()
```

計算量：O(N log X)

## 間違えやすいところ

- 時間の範囲は、`t − D` より後のものです。ちょうど `t − D` のりんごは入りません。

## 覚えておきたいこと

「長方形にいくつ入るか」の最大は、**点を「入る左端の範囲」に置きかえて**、片方の軸を動かす。

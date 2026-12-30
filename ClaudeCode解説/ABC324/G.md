# ABC324 G - Generate Arrays

[問題ページ](https://atcoder.jp/contests/abc324/tasks/abc324_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい方だけを動かす**

## 問題の要約

順列 A の数列に対して、Q 回、「s 番の数列から、x 個目より後の部分を取り出して、新しい i 番の数列にする」か、「s 番の数列から、x より大きい値を取り出して、新しい i 番の数列にする」を行います。操作ごとに、i 番の数列の長さを答えてください。

- N, Q ≤ 2×10^5

## 考え方

1つの数列を2つに分ける操作です。分けるときに、**小さい方だけ**を動かせば、1つの要素が動くたびに、入っている数列の長さは半分以下になります。だから、動く回数は、1つの要素につき `log N` 回以下です。

### 2つのリスト

数列ごとに、**双方向リスト**（前と次をつないだもの）を2つ持ちます。

- 並び順のリスト
- 値の小さい順のリスト

### 小さい方を見つける

- 「x 個目より後」：個数が分かっているので、少ない方の端からたどる
- 「x より大きい値」：値のリストの**両端から同時に**1つずつ進み、先に終わった方が小さい方

小さい方の要素を2つのリストから取り除き、並べ替えて、新しいリストを作ります。大きい方は、そのまま使い続けます。

小さい方が「残る部分」だったときは、番号を入れかえて、大きい方を新しい i 番とします。

## 小さい例で確認

入力
```text
10
1 8 7 4 5 6 3 2 9 10
5
2 0 4
1 1 2
1 0 2
2 2 5
2 3 2
```

出力
```text
6
4
2
3
1
```

1回目は 8 7 5 6 9 10 が取り出されます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    Q = data[N + 1]
    pos = [0] * (N + 1)
    for i, a in enumerate(A):
        pos[a] = i
    # 要素は値 1〜N で表す。0 は端
    next_p, prev_p = [0] * (N + 1), [0] * (N + 1)
    next_v, prev_v = [0] * (N + 1), [0] * (N + 1)

    def build(items):  # items は値の小さい順。[先頭, 末尾, 最小, 最大, 個数] を返す
        if not items:
            return [0, 0, 0, 0, 0]
        p = 0
        for v in items:
            prev_v[v] = p
            next_v[p] = v
            p = v
        next_v[p] = 0
        order = sorted(items, key=pos.__getitem__)
        p = 0
        for v in order:
            prev_p[v] = p
            next_p[p] = v
            p = v
        next_p[p] = 0
        return [order[0], order[-1], items[0], items[-1], len(items)]

    def remove(info, items):
        for v in items:
            a, b = prev_p[v], next_p[v]
            if a:
                next_p[a] = b
            else:
                info[0] = b
            if b:
                prev_p[b] = a
            else:
                info[1] = a
            a, b = prev_v[v], next_v[v]
            if a:
                next_v[a] = b
            else:
                info[2] = b
            if b:
                prev_v[b] = a
            else:
                info[3] = a
        info[4] -= len(items)

    lists = [build(list(range(1, N + 1)))]
    out = []
    for q in range(N + 2, N + 2 + 3 * Q, 3):
        t, s, x = data[q:q + 3]
        info = lists[s]
        size = info[4]
        small = []
        if t == 1:
            x = min(x, size)
            front = x <= size - x  # 残る部分の方が小さいか
            if front:
                v = info[0]
                for _ in range(x):
                    small.append(v)
                    v = next_p[v]
            else:
                v = info[1]
                for _ in range(size - x):
                    small.append(v)
                    v = prev_p[v]
        else:
            a, b = info[2], info[3]
            low, high = [], []
            while True:
                if a == 0 or a > x:  # 残る部分を全部見た
                    front, small = True, low
                    break
                if b == 0 or b <= x:  # 取り出す部分を全部見た
                    front, small = False, high
                    break
                low.append(a)
                high.append(b)
                a, b = next_v[a], prev_v[b]
        small.sort()
        remove(info, small)
        new = build(small)
        if front:  # 小さい方が s 番に残る
            lists[s] = new
            lists.append(info)
        else:
            lists.append(new)
        out.append(lists[-1][4])
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log² N + Q)

## 間違えやすいところ

- 取り出す部分が空のこともあります。

## 覚えておきたいこと

分ける操作では、**小さい方だけを動かす**と、全体で N log N 回で済む。

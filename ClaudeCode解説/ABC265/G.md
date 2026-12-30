# ABC265 G - 012 Inversion

[問題ページ](https://atcoder.jp/contests/abc265/tasks/abc265_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：質問をまとめて処理し、区間を短くする**

## 問題の要約

0, 1, 2 だけの数列に、「L〜R の転倒数を答える」「L〜R の 0 を S に、1 を T に、2 を U に置きかえる」を Q 回行います。

- N, Q ≤ 10^5

## 考え方

### 置きかえの種類は27通り

「0→S, 1→T, 2→U」という置きかえは、`3×3×3 = 27` 通りしかありません。続けて行った結果も、27通りのどれかです。

### 質問を500個ずつまとめる

500個の質問に出てくる L と R で数列を区切ると、最大1000個くらいの**区間**に分かれます。この500個の質問の間、同じ区間の中の数は、いつも同じ置きかえを受けます。だから、区間ごとに、

- 0, 1, 2 の個数
- 「前が x、後ろが y」の組の数（x ≠ y の6種類）

だけを先に数えておけば、どの置きかえをした後でも、その区間の個数と転倒数がすぐに分かります。27通りの置きかえの全部について、表にしておきます。

### 質問の処理

- 置きかえ：範囲の区間の「今の置きかえの番号」を更新する
- 転倒数：区間の中の転倒数の合計 + 違う区間の間の転倒数（個数の累積和から計算）

どちらも、長さ1000くらいの配列の計算なので、numpy で速くできます。500個が終わったら、数列に本当に置きかえをして、次の500個に進みます。

## 小さい例で確認

入力
```text
5 3
2 0 2 1 0
1 2 4
2 2 4 0 0 1
1 1 5
```

出力
```text
1
6
```

置きかえの後は 2 0 1 0 0 です。2 の後ろに4組、1 の後ろに2組あります。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, Q = int(data[0]), int(data[1])
A = data[2:2 + N].copy()
rest = data[2 + N:].tolist()
queries = []
pos = 0
for _ in range(Q):
    size = 3 if rest[pos] == 1 else 6
    queries.append(rest[pos:pos + size])
    pos += size

# 置きかえ (s, t, u) の番号は 9s + 3t + u
maps = np.array([[s, t, u] for s in range(3) for t in range(3) for u in range(3)])
# after[m2][m1] = m1 の後に m2 を行う置きかえの番号
after = np.array([[m2[m1[0]] * 9 + m2[m1[1]] * 3 + m2[m1[2]] for m1 in maps] for m2 in maps])
pairs = [(x, y) for x in range(3) for y in range(3) if x != y]
# 置きかえ m で、組 (x, y) が転倒になるか
turned = np.array([[m[x] > m[y] for x, y in pairs] for m in maps], dtype=np.int64)
# 置きかえ m で、x が v になるか
becomes = [(maps == v).astype(np.int64) for v in range(3)]

out = []
BATCH = 500
for start in range(0, Q, BATCH):
    batch = queries[start:start + BATCH]
    cuts = sorted({0, N} | {q[1] - 1 for q in batch} | {q[2] for q in batch})
    index = {c: i for i, c in enumerate(cuts)}
    cuts = np.array(cuts)
    n = len(cuts) - 1
    # 区間ごとの個数と、組の数
    is_x = [(A == x).astype(np.int64) for x in range(3)]
    total = [np.concatenate([[0], np.cumsum(f)]) for f in is_x]
    count = np.array([np.diff(t[cuts]) for t in total])
    pair_count = []
    for x, y in pairs:
        s = np.concatenate([[0], np.cumsum(is_x[y] * total[x][:-1])])
        pair_count.append(np.diff(s[cuts]) - total[x][cuts[:-1]] * count[y])
    inside = turned @ np.array(pair_count)  # inside[m][区間] = 区間の中の転倒数
    c0, c1, c2 = (b @ count for b in becomes)

    now = np.full(n, 0 * 9 + 1 * 3 + 2)  # 今の置きかえ（最初は何もしない）
    number = np.arange(n)
    for q in batch:
        l, r = index[q[1] - 1], index[q[2]]
        if q[0] == 2:
            now[l:r] = after[q[3] * 9 + q[4] * 3 + q[5]][now[l:r]]
        else:
            where = now[l:r] * n + number[l:r]
            zero, one, two = c0.take(where), c1.take(where), c2.take(where)
            # 後ろの区間の 1, 0 と、前の区間の 2, 1 の組
            before2 = np.cumsum(two) - two
            before1 = np.cumsum(one) - one
            ans = inside.take(where).sum() + before2.dot(zero + one) + before1.dot(zero)
            out.append(int(ans))
    where = np.repeat(now, np.diff(cuts))
    A = maps[where, A]
print("\n".join(map(str, out)))
```

計算量：O(Q ÷ B × N + Q × B)（B = 500）

## 間違えやすいところ

- 置きかえは同時に行います。0→1 にした後で、さらに 1→2 にしてはいけません。

## 覚えておきたいこと

質問を**いくつかずつまとめる**（クエリ平方分割）と、数列を少ない区間に縮めて計算できる。

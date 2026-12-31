# ABC235 D - Multiply and Rotate

[問題ページ](https://atcoder.jp/contests/abc235/tasks/abc235_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数を頂点にしたBFS**

## 問題の要約

1 から始めて、「a 倍する」「最後の桁を先頭に移す（10以上で、10の倍数でないときだけ）」を繰り返します。N にする最小の回数を求めてください（無理なら −1）。

- a, N < 10^6

## 考え方

どちらの操作でも、**桁数が減ることはありません**。だから、N が6桁以下なら、途中の数も全部 10^6 未満です。

数を頂点、操作を辺と考えて、1 から**幅優先探索（BFS）**をします。頂点は最大100万個なので間に合います。

## 小さい例で確認

入力
```text
3 72
```

出力
```text
4
```

1 → 3 → 9 → 27 → 72 です。

## コード

```python
a, N = map(int, input().split())
LIMIT = 10**6
dist = [-1] * LIMIT
dist[1] = 0
queue = [1]
for x in queue:
    nexts = [x * a]
    if x >= 10 and x % 10 != 0:
        s = str(x)
        nexts.append(int(s[-1] + s[:-1]))
    for y in nexts:
        if y < LIMIT and dist[y] < 0:
            dist[y] = dist[x] + 1
            queue.append(y)
print(dist[N])
```

計算量：O(10^6)

## 間違えやすいところ

- 10 の倍数は移せないので、「先頭が 0 になって桁が減る」ことはありません。

## 覚えておきたいこと

「最小の回数」で状態が 10^6 個くらいなら、**BFS**。

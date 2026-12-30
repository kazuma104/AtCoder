# ABC253 G - Swap Many Times

[問題ページ](https://atcoder.jp/contests/abc253/tasks/abc253_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つのxの分は「最後を先頭へ」**

## 問題の要約

組 (x, y)（x < y ≤ N）を辞書順に並べ、L 番目から R 番目までの組について、順に A_x と A_y を入れかえます（A は最初 1〜N）。最後の A を求めてください。

- N ≤ 2×10^5

## 考え方

### x が同じ組を全部行うと

(x, x+1), (x, x+2), …, (x, N) を順に行うと、`a, b, c, d → d, a, b, c` のように、**一番後ろのものが x の場所に来て、ほかが1つずつ後ろへずれ**ます。

これを x, x+1, …, x+m−1 と m 回続けて行うと、

- 後ろの m 個が、**逆の順番**で前に並ぶ
- 残りは、そのままの順番で後ろへずれる

### 全体

L から R までは、「途中から始まる最初の x」「全部行う x が続く部分」「途中で終わる最後の x」に分けられます。最初と最後は、それぞれ N 回以下なので、そのまま入れかえます。真ん中は、上の性質で一度に計算します。

## 小さい例で確認

入力
```text
4 1 5
```

出力
```text
4 3 1 2
```

x=1 を全部で 4 1 2 3、(2,3), (2,4) で 4 3 1 2 です。

## コード

```python
N, L, R = map(int, input().split())
A = list(range(N + 1))
x = 1
first = 1  # (x, x+1) が何番目か
# L が入っている x まで進む
while first + (N - x) <= L:
    first += N - x
    x += 1


def do(x, start, end):  # x の組のうち、start 〜 end 番目だけを行う
    for k in range(max(start, L), min(end, R) + 1):
        y = x + 1 + (k - start)
        A[x], A[y] = A[y], A[x]


do(x, first, first + N - x - 1)  # 最初の x（途中から）
first += N - x
x += 1
begin = x
while x < N and first + (N - x) - 1 <= R:  # 全部行う x を数える
    first += N - x
    x += 1
m = x - begin
if m > 0:
    A[begin:] = A[N - m + 1:][::-1] + A[begin:N - m + 1]
if x < N:
    do(x, first, first + N - x - 1)  # 最後の x（途中まで）
print(*A[1:])
```

計算量：O(N)

## 間違えやすいところ

- 最初の x だけで R まで終わることもあります（`min(…, R)` で止める）。

## 覚えておきたいこと

たくさんの操作は、**まとまりごとに何が起きるか**を小さい例で調べる。

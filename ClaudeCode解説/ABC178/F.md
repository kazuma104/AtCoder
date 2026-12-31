# ABC178 F - Contrast

[問題ページ](https://atcoder.jp/contests/abc178/tasks/abc178_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ずらして重なりを避ける**

## 問題の要約

小さい順に並んだ列 A, B があります。B を並べ替えて、全部の i で A_i ≠ B_i にできるか判定し、できるなら1つ答えてください。

- N ≤ 2×10^5

## 考え方

### できない場合

ある数 v について、`A の中の v の個数 + B の中の v の個数 > N` なら、どうやっても重なるので `No` です。

### できる場合

B を**右に x 個ずらす**（はみ出した分は先頭に戻す）だけで、必ず条件を満たせます。

A の中の v は、`(v より小さい数の個数)+1` 番目から `(v 以下の数の個数)` 番目までに並んでいます。B の v のかたまりを、A の v のかたまりより後ろへ全部動かすには、

```
(A の v 以下の個数) − (B の v より小さい数の個数)
```

だけずらせば足ります。全部の v についての最大値を x とします。ずらしすぎて、1周して重なることはありません（個数の合計が N 以下だからです）。

## 小さい例で確認

入力
```text
3
1 1 2
1 2 3
```

出力
```text
Yes
2 3 1
```

v = 1 で 2 − 0 = 2、v = 2 で 3 − 1 = 2 なので、2つずらします。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

count_a = [0] * (N + 1)
count_b = [0] * (N + 1)
for a in A:
    count_a[a] += 1
for b in B:
    count_b[b] += 1

if any(x + y > N for x, y in zip(count_a, count_b)):
    print("No")
else:
    shift = 0
    until_a = 0  # A の v 以下の個数
    below_b = 0  # B の v より小さい数の個数
    for v in range(1, N + 1):
        until_a += count_a[v]
        shift = max(shift, until_a - below_b)
        below_b += count_b[v]
    shift %= N
    print("Yes")
    print(*(B[N - shift:] + B[:N - shift]))
```

計算量：O(N)

## 間違えやすいところ

- 答えは何通りもあり、条件を満たせばどれでも正解です。

## 覚えておきたいこと

並んだ列同士の重なりは、**まとめてずらす**と避けられる。

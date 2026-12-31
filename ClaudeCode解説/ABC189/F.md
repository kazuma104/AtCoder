# ABC189 F - Sugoroku2

[問題ページ](https://atcoder.jp/contests/abc189/tasks/abc189_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：答えを文字で置く**

## 問題の要約

0〜N のマスの双六で、1〜M の目が同じ確率で出ます。K 個のマスに止まると、0 に戻されます。ゴール（N 以上）までの回数の期待値を求めてください（無理なら −1）。

- N, M ≤ 10^5、K ≤ 10

## 考え方

`E[i]` = マス i からゴールまでの期待値、とします。

- i ≥ N：0
- 「振り出しに戻る」のマス：`E[i] = E[0]`
- それ以外：`E[i] = 1 + (E[i+1] + ... + E[i+M]) ÷ M`

困ったことに、後ろから計算したいのに、まだ分からない `E[0]` が出てきます。

### 文字のまま計算する

`E[0]` を x と置いて、どの値も `E[i] = a × x + b` の形で持ちます。後ろから a と b を計算していくと、最後に

```
x = a × x + b   →   x = b ÷ (1 − a)
```

となって、答えが求まります。直後の M 個の合計は、1つ進むたびに足し引きして更新します。

### 無理な場合

「振り出しに戻る」が **M 個続いている**と、飛び越えられないので −1 です。

## 小さい例で確認

入力
```text
2 2 0
```

出力
```text
1.5
```

E[1] = 1、E[0] = 1 + (1 + 0)/2 = 1.5 です。

## コード

```python
N, M, K = map(int, input().split())
back = [False] * (N + 1)
if K > 0:
    for a in map(int, input().split()):
        back[a] = True

run = longest = 0  # 「戻る」マスが続く長さ
for b in back:
    run = run + 1 if b else 0
    longest = max(longest, run)

if longest >= M:
    print(-1)
else:
    # E[i] = a[i] * x + b[i]
    a = [0.0] * (N + M + 1)
    b = [0.0] * (N + M + 1)
    sum_a = sum_b = 0.0  # 直後の M 個の合計
    for i in range(N - 1, -1, -1):
        sum_a += a[i + 1] - a[i + 1 + M] if i + 1 + M <= N + M else a[i + 1]
        sum_b += b[i + 1] - b[i + 1 + M] if i + 1 + M <= N + M else b[i + 1]
        if back[i]:
            a[i] = 1.0
        else:
            a[i] = sum_a / M
            b[i] = sum_b / M + 1
    print(b[0] / (1 - a[0]))
```

計算量：O(N + M)

## 間違えやすいところ

- 「無理かどうか」を小数の計算（1 − a が 0 か）で判定すると、誤差で間違えることがあります。

## 覚えておきたいこと

自分自身に戻る期待値は、**文字で置いて最後に方程式**を解く。

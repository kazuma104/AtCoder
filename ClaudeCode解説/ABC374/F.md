# ABC374 F - Shipping

[問題ページ](https://atcoder.jp/contests/abc374/tasks/abc374_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次に出荷できる日を状態にする**

## 問題の要約

注文 i は T_i 日に発生します（小さい順）。1回の出荷で K 個まで出せて、出荷した後は X 日間、次の出荷ができません。「出荷日 − T_i」の合計を最小にしてください。

- N ≤ 100、日は 10^12 以下

## 考え方

注文は、早い順に出荷すればよいです。だから、1回の出荷は「連続する番号の注文」になります。

i 番目から j 番目までを1回で出すとき、出荷日は、できるだけ早い `max(次に出荷できる日, T_j)` です。

### 状態

`state[i]` = 「i 個目まで出荷し終わったとき」の、`{次に出荷できる日: 不満度の最小}`

次に出荷できる日は、`T_j + X × 回数` の形にしかならないので、多くても `N²` 種類です。日の種類は多く見えますが、実際に出てくるのは、ずっと少ないです。

さらに、「日が遅いのに、不満度も大きい」状態は、使う意味がないので捨てます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 2 3
1 5 6 8 10
```

出力
```text
3
```

1 日に1個目、6 日に2個（不満度 1）、10 日に2個（不満度 2）です。

## コード

```python
def main():
    N, K, X = map(int, input().split())
    T = list(map(int, input().split()))
    total = [0]
    for t in T:
        total.append(total[-1] + t)
    state = [{} for _ in range(N + 1)]
    state[0][0] = 0
    for i in range(N):
        best = 1 << 100
        for day, cost in sorted(state[i].items()):
            if cost >= best:  # もっと早くて、不満度も小さい状態がある
                continue
            best = cost
            for j in range(i + 1, min(N, i + K) + 1):  # i+1 〜 j 番目を出す
                ship = max(day, T[j - 1])
                c = cost + ship * (j - i) - (total[j] - total[i])
                after = state[j]
                if c < after.get(ship + X, 1 << 100):
                    after[ship + X] = c
    print(min(state[N].values()))


main()
```

計算量：O(N³ K) 以下（実際はずっと少ない）

## 間違えやすいところ

- 日数は 10^12 まであるので、1日ずつの DP はできません。

## 覚えておきたいこと

大きい時刻の DP は、**実際に出てくる時刻だけ**を辞書で持つ。

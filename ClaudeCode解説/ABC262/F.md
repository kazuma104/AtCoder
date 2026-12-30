# ABC262 F - Erase and Rotate

[問題ページ](https://atcoder.jp/contests/abc262/tasks/abc262_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：回す場合と回さない場合をくらべる**

## 問題の要約

順列 P に対して、「1つ消す」か「最後のものを先頭に移す」を合わせて K 回まで行えます。できる列の中で、辞書順で一番小さいものを求めてください。

- N ≤ 2×10^5、K ≤ N − 1

## 考え方

### 回さない場合

K 個まで消して、辞書順で最小にします。これは**スタック**の貪欲法です。前から順に見て、「スタックの一番上の方が大きくて、まだ消せる」間は、上を消してから積みます。

余った回数は、後ろから消すのに使います（短い方が辞書順で小さい）。

### 回す場合

後ろの K 個の中のどれかを先頭に持ってきます。先頭は小さいほどよいので、**後ろの K 個の中で一番小さいもの**（場所 i）を選びます。

i から最後までは、1つずつ「先頭に移す」か「消す」かで、どちらも1回です。だから、`N − i` 個分の回数を最初に払えば、この部分は**ただで消せる**と考えられます。

並びは `P[i:] + P[:i]` となり、前半は消す費用 0、後半は費用 1 として、同じスタックの貪欲法をします。

2つの結果の、辞書順で小さい方が答えです。

## 小さい例で確認

入力
```text
5 3
4 5 2 3 1
```

出力
```text
1 2 3
```

1 を先頭に移し（1回）、4 と 5 を消します（2回）。

## コード

```python
def main():
    N, K = map(int, input().split())
    P = list(map(int, input().split()))

    def smallest(sequence, free, budget):
        # 最初の free 個はただで消せる。ほかは 1 回ずつ、budget 回まで
        value = []
        cost = []
        for i, x in enumerate(sequence):
            while value and value[-1] > x and cost[-1] <= budget:
                value.pop()
                budget -= cost.pop()
            value.append(x)
            cost.append(0 if i < free else 1)
        # 余った分で、後ろから消す（1 つは残す）
        while len(value) > 1 and cost[-1] <= budget:
            value.pop()
            budget -= cost.pop()
        return value

    ans = smallest(P, 0, K)
    if K > 0:
        i = P.index(min(P[N - K:]))
        ans = min(ans, smallest(P[i:] + P[:i], N - i, K - (N - i)))
    print(*ans)


main()
```

計算量：O(N)

## 間違えやすいところ

- 先頭に移してから消すと2回かかりますが、移さずに直接消せば1回で済みます。

## 覚えておきたいこと

辞書順の最小は、**先頭をできるだけ小さく**。K 個消す最小の列は**スタック**で作る。

# ABC458 G - Children Yearn for the Evil Kindergarten

[問題ページ](https://atcoder.jp/contests/abc458/tasks/abc458_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろから、「1人増やすのに必要なメダル」の列を持つ**

## 問題の要約

園児が N 日間のゲームをします。i 日目は、全員のメダルを集めて A_i 枚を加え、自由に配り直します。B_i 枚払えない園児は脱落し、払った後に C_i 枚以上持つ園児は、脱出できます（持っているメダルごと）。脱出する園児の人数の最大を求めてください（N の合計は 3×10^5 以下）。

## 考え方

最後まで脱出しない園児にメダルを使うのは、むだです。だから、今残っている園児は、全員がいつか脱出すると考えます。

### 必要なメダル

`need_i(k)` = 「i 日目の朝に k 人が残っていて、全員が脱出するために、前の日から持ち越しておくべきメダルの最小の枚数」とします。i 日目に e 人が脱出すると、

```
need_i(k) = max(0, B_i k − A_i + min_e ( C_i e + need_{i+1}(k − e) ))
```

答えは、`need_1(k) = 0` となる最大の k です。

### 差の列で持つ

need は、k を 1 増やすごとの増え方 `m_1 ≤ m_2 ≤ m_3 ≤ …` が、だんだん大きくなる（下にふくらんだ形）ので、この**増え方の列**を持ちます。1日もどるごとに、

1. `min_e`：脱出させれば 1 人あたり C_i で済むので、**C_i より大きい増え方は全部 C_i にする**（列の後ろを変えるだけ）
2. `+ B_i k`：全部の増え方に B_i を足す（全体に足す数を1つ持てばよい）
3. `− A_i` と `max(0, …)`：列の前から、合計 A_i の分だけ **0 にする**

どれも、列の前か後ろを変えるだけで、下にふくらんだ形のままです。同じ増え方は「値と個数」でまとめておけば、1日に増えるまとまりは 3 つ以下なので、全体で O(N) です。

最後（N 日目の後）は、だれも残れないので、1日目の操作 1 で、列は「C_N が無限に続く」形になります。答えは、最後の列の、0 の個数です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
1
10 2 1
2
5 1 9
4 1 1
```

出力
```text
3
3
```

1つ目は、1 人に 3 枚ずつで 3 人です。

## コード

```python
import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        line = deque()  # (増え方 - plus, 個数)
        plus = 0
        zero = 0
        for i in range(p + 3 * N - 2, p, -3):
            a, b, c = data[i], data[i + 1], data[i + 2]
            # 1. C より大きい増え方を、全部 C にする（後ろは無限に続く）
            while line and line[-1][0] + plus >= c:
                line.pop()
            line.append((c - plus, 1 << 60))
            # 2. 全部に B を足す
            plus += b
            # 3. 前から、合計 A の分を 0 にする
            zero = 0
            while True:
                m, n = line.popleft()
                m += plus
                k = min(n, a // m)
                zero += k
                a -= k * m
                if k < n:
                    if n - k > 1:
                        line.appendleft((m - plus, n - k - 1))
                    line.appendleft((m - a - plus, 1))
                    break
            if zero:
                line.appendleft((-plus, zero))
        out.append(zero)
        p += 1 + 3 * N
    print("\n".join(map(str, out)))


main()
```

計算量：O(N)

## 間違えやすいところ

- 前から順に「今日脱出させるか」を決めると、後で足りなくなることがあります。

## 覚えておきたいこと

人数を変数にした最小コストが**下にふくらんだ形**なら、1人ごとの増え方の列を、前後だけ変えながら持つ。

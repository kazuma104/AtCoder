# ABC343 D - Diversity of Scores

[問題ページ](https://atcoder.jp/contests/abc343/tasks/abc343_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：得点ごとに、その得点の人数を数える**

## 問題の要約

N 人の得点は、最初は全部 0 点です。i 秒後に、選手 A_i の得点が B_i 点増えます。それぞれの時点で、得点の種類数を答えてください。

- N, T ≤ 2×10^5

## 考え方

`count[点数]` = その点数の人数、という辞書を持ちます。種類数は、**辞書に入っている点数の個数**です。

得点が変わるのは1人だけなので、

1. 前の点数の人数を1減らす。0 になったら辞書から消す
2. 新しい点数の人数を1増やす

とすれば、1回 O(1) です。

## 小さい例で確認

入力
```text
3 4
1 10
3 20
2 10
2 10
```

出力
```text
2
3
2
2
```

最後は 10, 20, 20 点です。

## コード

```python
import sys
input = sys.stdin.readline

N, T = map(int, input().split())
score = [0] * (N + 1)
count = {0: N}
out = []
for _ in range(T):
    a, b = map(int, input().split())
    old = score[a]
    count[old] -= 1
    if count[old] == 0:
        del count[old]
    score[a] = old + b
    count[old + b] = count.get(old + b, 0) + 1
    out.append(len(count))
print("\n".join(map(str, out)))
```

計算量：O(N + T)

## 間違えやすいところ

- 人数が 0 になった点数を消さないと、種類数が多くなってしまいます。

## 覚えておきたいこと

種類数は、**個数の辞書**を持ち、0 になったら消す。

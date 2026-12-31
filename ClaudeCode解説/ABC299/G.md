# ABC299 G - Minimum Permutation

[問題ページ](https://atcoder.jp/contests/abc299/tasks/abc299_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後で出てくるなら、大きい数を捨てる**

## 問題の要約

1〜M が全部1回以上出てくる数列 A があります。1〜M を1回ずつ含む長さ M の部分列のうち、辞書順で最小のものを答えてください。

- M ≤ N ≤ 2×10^5

## 考え方

前から順に見て、**スタック**に積んでいきます。

新しい数 a が来たとき、a がもうスタックにあれば、何もしません。なければ、積む前に、スタックの一番上の数 t を見て、

- t が a より**大きく**
- t が、この後にも**もう一度出てくる**

なら、t を取り除きます（後で入れ直せるので、小さい a を前に出す方が得）。これを、できなくなるまで繰り返してから、a を積みます。

「この後にも出てくるか」は、数ごとの最後の場所を先に調べておけば分かります。

どの数も、積むのと取り除くのは、出てきた回数までなので、全体で O(N) です。

## 小さい例で確認

入力
```text
4 3
2 3 1 3
```

出力
```text
2 1 3
```

1 が来たとき、3 は後でも出てくるので取り除きます。2 はもう出てきません。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
last = {a: i for i, a in enumerate(A)}  # 最後に出てくる場所
stack = []
inside = [False] * (M + 1)
for i, a in enumerate(A):
    if inside[a]:
        continue
    while stack and stack[-1] > a and last[stack[-1]] > i:
        inside[stack.pop()] = False
    stack.append(a)
    inside[a] = True
print(*stack)
```

計算量：O(N)

## 間違えやすいところ

- すでにスタックにある数が来たときは、取り除く処理もしないで飛ばします。

## 覚えておきたいこと

辞書順で最小の部分列は、**「後でも使えるなら、大きいものを捨てる」スタック**で作る。

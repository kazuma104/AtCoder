# ABC313 D - Odd or Even

[問題ページ](https://atcoder.jp/contests/abc313/tasks/abc313_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つずつ抜いて聞く**

## 問題の要約

（対話形式の問題）0 と 1 の、長さ N の隠された列 A があります。「違う K か所（K は奇数）を選んで、その合計の偶奇を聞く」質問を N 回まで行い、A を全部当ててください。

- K < N ≤ 1000

## 考え方

### 最初の K + 1 個

最初の `K + 1` 個の中から、**1つだけ抜いた** K 個について聞くことを、K + 1 回行います。i を抜いたときの答えを `t_i` とします。

全部の `t_i` を足すと、どの A もちょうど K 回ずつ数えられます。K は奇数なので、偶奇だけ見れば、`t の合計の偶奇 = A の合計の偶奇` です。これで、K + 1 個の合計の偶奇が分かります。

i を抜いた合計と、全体の合計の差が A_i なので、`A_i = 全体 XOR t_i` です。

### 残りの N − K − 1 個

もう分かっている K − 1 個と、知りたい1個を合わせて聞けば、1回で1つ分かります。

質問は、合わせてちょうど N 回です。

## 小さい例で確認

```text
（省略）
```

N = 5, K = 3 なら、最初の4個から1つずつ抜いて4回、残りの1個を1回聞きます。

## コード

```python
N, K = map(int, input().split())


def ask(places):
    print("?", *places, flush=True)
    return int(input())


first = list(range(1, K + 2))
t = [ask([x for x in first if x != i]) for i in first]
total = sum(t) % 2
A = [total ^ x for x in t]
known = sum(A[:K - 1]) % 2
for i in range(K + 2, N + 1):
    A.append(ask(first[:K - 1] + [i]) ^ known)
print("!", *A, flush=True)
```

計算量：質問は N 回

## 間違えやすいところ

- K = 1 のときは、K − 1 = 0 個なので、知りたい1個だけを聞くことになります。

## 覚えておきたいこと

「1つだけ抜いた合計」を全部集めると、**全体の合計**が分かる。

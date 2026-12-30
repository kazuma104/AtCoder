# ABC030 D - へんてこ辞書

[問題ページ](https://atcoder.jp/contests/abc030/tasks/abc030_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ループの利用**

## 問題の要約

単語 i の説明には「単語 b_i と同じ」とだけ書いてあります。単語 a から始めて k 回たどると、どの単語に着きますか。

- N ≤ 10^5、**k ≤ 10^100000**

## 考え方

### 必ずループに入る

単語は N 個しかないので、たどっていくと、いつか同じ単語に戻ります。そこから先は同じ繰り返しです。

```
a → ... → [ループの入口 → ... → ] → ループの入口 → ...
```

訪れた順にリスト `order` に入れ、ループの入口の位置 `head` を見つけます。

- k が `order` の長さより小さい → `order[k]` がそのまま答え
- それ以外 → ループの中の `(k − head) を L で割った余り` 番目（L はループの長さ）

### k が10万桁ある

k は大きすぎるので、文字列のまま扱います。余りは、上の桁から順に筆算のように求められます。

```
余り = (余り × 10 + 次の数字) % L
```

k が7桁以上なら、必ず N より大きいので、ループの中に入っています。

## 小さい例で確認

入力
```text
4 1
5
2 3 4 2
```

出力
```text
3
```

1 → 2 → 3 → 4 → 2 → 3 と進みます。5回たどると 3 です。

## コード

```python
N, a = map(int, input().split())
k = input().strip()  # 大きいので文字列のまま
b = [0] + list(map(int, input().split()))

order = []  # 訪れた順
index = [-1] * (N + 1)
v = a
while index[v] == -1:
    index[v] = len(order)
    order.append(v)
    v = b[v]
head = index[v]  # ループの入口
L = len(order) - head

if len(k) <= 6 and int(k) < len(order):
    print(order[int(k)])
else:
    remainder = 0
    for digit in k:
        remainder = (remainder * 10 + int(digit)) % L
    print(order[head + (remainder - head) % L])
```

計算量：O(N + k の桁数)

## 間違えやすいところ

- 最近の Python では、4300桁を超える文字列を `int()` に変えるとエラーになります。
- ループに入る前の部分（head 個）を引いてから余りを考えます。

## 覚えておきたいこと

何回もたどる問題は**ループ**。巨大な数の余りは、**桁ごと**に計算できる。

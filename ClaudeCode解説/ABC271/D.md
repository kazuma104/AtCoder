# ABC271 D - Flip and Adjust

[問題ページ](https://atcoder.jp/contests/abc271/tasks/abc271_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：できる合計を1枚ずつ記録する**

## 問題の要約

N 枚のカードの表に a_i、裏に b_i が書かれています。見えている数の合計をちょうど S にできるか判定し、できるなら置き方を1つ答えてください。

- N ≤ 100、S ≤ 10000

## 考え方

`can[i][s]` = 最初の i 枚で、合計を s にできるか、という表を作ります（ナップサック DP）。

```
can[i+1][s] = can[i][s − a_i] または can[i][s − b_i]
```

### 置き方の復元

最後のカードから順に、もどっていきます。i 枚目まで合計 s のとき、

- `can[i−1][s − a_i]` が正しいなら、表（H）にして s を a_i 減らす
- そうでなければ、裏（T）にして s を b_i 減らす

表がマイナスの番号にならないように気をつけます。

## 小さい例で確認

入力
```text
3 11
1 4
2 3
5 7
```

出力
```text
Yes
THH
```

4 + 2 + 5 = 11 です。

## コード

```python
N, S = map(int, input().split())
cards = [tuple(map(int, input().split())) for _ in range(N)]
can = [[False] * (S + 1) for _ in range(N + 1)]
can[0][0] = True
for i, (a, b) in enumerate(cards):
    for s in range(S + 1):
        if can[i][s]:
            for x in (a, b):
                if s + x <= S:
                    can[i + 1][s + x] = True
if not can[N][S]:
    print("No")
else:
    print("Yes")
    answer = []
    s = S
    for i in range(N - 1, -1, -1):  # 最後のカードからもどる
        a, b = cards[i]
        if s >= a and can[i][s - a]:
            answer.append("H")
            s -= a
        else:
            answer.append("T")
            s -= b
    print("".join(reversed(answer)))
```

計算量：O(NS)

## 間違えやすいところ

- 最後の結果だけを残すと、置き方が分からなくなります。1枚ごとの表を全部残します。

## 覚えておきたいこと

方法を1つ答える DP は、**表を残しておいて、最後から逆にたどる**。

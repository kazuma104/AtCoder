# ABC298 C - Cards Query Problem

[問題ページ](https://atcoder.jp/contests/abc298/tasks/abc298_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：箱ごとと、数ごとの両方で記録する**

## 問題の要約

N 個の箱があります。「数 i を書いたカードを箱 j に入れる」「箱 i のカードの数を小さい順に全部答える」「数 i のカードが入っている箱の番号を小さい順に答える（同じ箱は1回だけ）」を Q 回行ってください。

- N, Q ≤ 2×10^5、出力する数は合計 2×10^5 個以下

## 考え方

2種類の質問に答えるために、記録を2つ持ちます。

- `cards[j]` = 箱 j に入っている数の**リスト**（同じ数も全部入れる）
- `boxes[i]` = 数 i が入っている箱の**集合**（同じ箱は1つになる）

カードを入れるときに、両方に書き込みます。質問が来たら、並べ替えて出力します。出力の合計が少ないので、毎回並べ替えても間に合います。

## 小さい例で確認

入力
```text
3
5
1 1 2
1 2 2
1 1 2
2 2
3 1
```

出力
```text
1 1 2
2
```

箱2には 1, 2, 1 が入っています。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
Q = int(input())
cards = {}
boxes = {}
for _ in range(Q):
    query = list(map(int, input().split()))
    if query[0] == 1:
        _, i, j = query
        cards.setdefault(j, []).append(i)
        boxes.setdefault(i, set()).add(j)
    elif query[0] == 2:
        print(*sorted(cards[query[1]]))
    else:
        print(*sorted(boxes[query[1]]))
```

計算量：O(Q log Q)

## 間違えやすいところ

- 同じ質問が何度も来ることがありますが、出力の合計が限られているので大丈夫です。

## 覚えておきたいこと

2つの見方で聞かれるなら、**記録も2つ持つ**。

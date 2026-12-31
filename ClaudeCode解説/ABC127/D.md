# ABC127 D - Integer Cards

[問題ページ](https://atcoder.jp/contests/abc127/tasks/abc127_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：まとめて並べ替え**

## 問題の要約

N 枚のカードに数が書かれています。M 回の操作で「B_j 枚まで選んで、C_j に書き換える」ことができます。最後の合計の最大値を求めてください。

- N, M ≤ 10^5

## 考え方

書き換えは「数 C_j のカードを B_j 枚もらい、最後に好きな N 枚を残す」のと同じです。

だから、最初のカード（それぞれ1枚）と、もらえるカード（C_j が B_j 枚）を全部まとめて、**大きい順に N 枚**選べば最大です。

C_j を B_j 個ずつ本当に並べると最大 10^10 個になるので、(数, 枚数) の組のまま扱います。

## 小さい例で確認

入力
```text
3 2
5 1 4
2 3
1 5
```

出力
```text
14
```

5, 5, 4 を選んで 14 です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
cards = [(int(a), 1) for a in input().split()]
for _ in range(M):
    B, C = map(int, input().split())
    cards.append((C, B))
cards.sort(reverse=True)

total = 0
rest = N  # あと何枚選ぶか
for value, count in cards:
    use = min(count, rest)
    total += value * use
    rest -= use
print(total)
```

計算量：O((N + M) log(N + M))

## 間違えやすいところ

- 操作の順番は関係ありません。順番どおりに処理しようとすると難しくなります。

## 覚えておきたいこと

「書き換える」は「**もらって、大きい方から選ぶ**」と言い換える。

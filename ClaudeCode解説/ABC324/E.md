# ABC324 E - Joint Two Strings

[問題ページ](https://atcoder.jp/contests/abc324/tasks/abc324_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前から合う長さと、後ろから合う長さ**

## 問題の要約

N 個の文字列 S_i と、文字列 T があります。S_i と S_j をつなげた文字列が、T を部分列（飛び飛びでもよい）として含む組 (i, j) は何通りですか。

- N ≤ 5×10^5、文字数の合計 ≤ 5×10^5

## 考え方

つなげた文字列で T を作るとき、T の前の方は S_i から、後ろの方は S_j から取ります。

- `front[i]` = S_i から、T の**先頭から**何文字分作れるか（前から順に、できるだけ早く合わせる）
- `back[j]` = S_j から、T の**後ろから**何文字分作れるか

とすると、条件は `front[i] + back[j] ≥ |T|` です。

back の値ごとの個数を数えて、累積和を作れば、それぞれの i について、`back ≥ |T| − front[i]` となる j の個数がすぐに分かります。

## 小さい例で確認

入力
```text
3 bac
abba
bcb
aaca
```

出力
```text
3
```

(abba, bcb), (abba, aaca), (bcb, aaca) の3通りです。

## コード

```python
import sys
input = sys.stdin.readline


def match(S, T):  # S の部分列で、T の先頭から何文字作れるか
    k = 0
    for c in S:
        if c == T[k]:
            k += 1
            if k == len(T):
                break
    return k


N, T = input().split()
reverse_T = T[::-1]
n = len(T)
front = []
count = [0] * (n + 2)  # back の値ごとの個数
for _ in range(int(N)):
    S = input().strip()
    front.append(match(S, T))
    count[match(S[::-1], reverse_T)] += 1
for k in range(n, -1, -1):  # k 以上の個数にする
    count[k] += count[k + 1]
print(sum(count[n - f] for f in front))
```

計算量：O(文字数の合計 + N)

## 間違えやすいところ

- i と j は同じでもよく、順番も区別します。

## 覚えておきたいこと

2つをつなげる条件は、**片方ずつの長さに分けて**、個数を数えておく。

# ABC271 F - XOR on Grid Path

[問題ページ](https://atcoder.jp/contests/abc271/tasks/abc271_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中の斜めの線で出会う**

## 問題の要約

N×N のマスに数が書かれています。左上から右下まで、右か下に進み、通った数の XOR が 0 になる道は何通りですか。

- N ≤ 20

## 考え方

道は全部で `C(38, 19)` = 約350億通りあり、全部は調べられません。

そこで、道を真ん中（右上から左下への斜めの線）で半分に分けます。

- 左上から斜めの線までの道：`2^19` = 約52万通り
- 右下から斜めの線までの道：同じく約52万通り

どちらも全部調べられます（**半分全列挙**）。

斜めの線の上のマスごとに、「XOR の値 → 道の数」の辞書を、左上からと右下からの2つ作ります。同じマスで XOR の値が**同じ**なら、つなげて 0 になります。

斜めの線のマスの数は、片方だけに入れるように気をつけます。

## 小さい例で確認

入力
```text
2
1 5
2 3
```

出力
```text
1
```

1^5^3 = 7、1^2^3 = 0 なので、下を通る道だけです。

## コード

```python
from collections import Counter

N = int(input())
A = [list(map(int, input().split())) for _ in range(N)]


def half(A):  # 左上から斜めの線まで。XOR の値ごとの道の数
    now = [Counter({A[0][0]: 1})]
    for s in range(1, N):
        following = [Counter() for _ in range(s + 1)]
        for i, table in enumerate(now):  # マス (i, s-1-i)
            for x, c in table.items():
                following[i][x ^ A[i][s - i]] += c  # 右へ
                following[i + 1][x ^ A[i + 1][s - 1 - i]] += c  # 下へ
        now = following
    return now


first = half(A)
flipped = [row[::-1] for row in A[::-1]]
second = half(flipped)
ans = 0
for i in range(N):
    j = N - 1 - i
    other = second[N - 1 - i]  # 逆から見た同じマス
    for x, c in first[i].items():
        ans += c * other.get(x ^ A[i][j], 0)  # A[i][j] は両方に入っているので 1 回消す
print(ans)
```

計算量：O(2^N × N)

## 間違えやすいところ

- 斜めの線のマスの数を両方に入れると、XOR で消えてしまいます。

## 覚えておきたいこと

全部で X 通りが無理でも、**半分ずつなら √X 通り**で済む。

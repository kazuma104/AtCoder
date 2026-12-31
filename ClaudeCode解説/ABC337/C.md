# ABC337 C - Lining Up 2

[問題ページ](https://atcoder.jp/contests/abc337/tasks/abc337_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「自分の後ろの人」の表を作る**

## 問題の要約

N 人が1列に並んでいます。人 i は、人 A_i のすぐ後ろにいます（A_i = −1 なら先頭）。先頭から順に、人の番号を答えてください。

- N ≤ 3×10^5

## 考え方

与えられるのは「自分の前の人」ですが、先頭から順にたどるには、「**自分の後ろの人**」が必要です。

そこで、`after[A_i] = i` という表を作ります。先頭の人から始めて、`after` をたどっていけば、順番に答えられます。

## 小さい例で確認

入力
```text
6
4 1 -1 5 3 2
```

出力
```text
3 5 4 1 2 6
```

3 の後ろは 5、5 の後ろは 4、… とたどります。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
after = [0] * (N + 1)
first = 0
for i, a in enumerate(A, 1):
    if a == -1:
        first = i
    else:
        after[a] = i
line = []
person = first
while person:
    line.append(person)
    person = after[person]
print(*line)
```

計算量：O(N)

## 間違えやすいところ

- 毎回「前が x の人」を探すと、O(N²) になります。

## 覚えておきたいこと

たどりたい向きと逆の情報なら、**逆向きの表**を先に作る。

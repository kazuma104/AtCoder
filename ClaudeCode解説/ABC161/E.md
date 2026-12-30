# ABC161 E - Yutori

[問題ページ](https://atcoder.jp/contests/abc161/tasks/abc161_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：早い予定と遅い予定をくらべる**

## 問題の要約

N 日のうち K 日働きます。働いたら次の C 日間は休み、`x` の日は働けません。**必ず働く日**を全部答えてください。

- N ≤ 2×10^5

## 考え方

- 前から順に、働ける日があればすぐ働く → i 回目の仕事が**一番早い日** `left[i]`
- 後ろから順に、同じようにする → i 回目の仕事が**一番遅い日** `right[i]`

どんな予定でも、i 回目の仕事は left[i] から right[i] の間です。

`left[i] = right[i]` なら、その日は必ず働きます。違うなら、「前の i−1 回は早い予定、残りは…」と組み合わせて、その日を避けられます。

## 小さい例で確認

入力
```text
6 2 2
oxxoxo
```

出力
```text
1
```

早い予定は 1, 4 日目、遅い予定は 1, 6 日目です。1回目だけが同じ日です。

## コード

```python
N, K, C = map(int, input().split())
S = input()


def schedule(s):
    # 前から順に、できるだけ早く K 回働く日
    days = []
    i = 0
    while len(days) < K:
        if s[i] == "o":
            days.append(i)
            i += C
        i += 1
    return days


left = schedule(S)
right = [N - 1 - i for i in schedule(S[::-1])][::-1]
for a, b in zip(left, right):
    if a == b:
        print(a + 1)
```

計算量：O(N)

## 間違えやすいところ

- 働ける日を1日ずつ外して調べると、O(N²) になります。

## 覚えておきたいこと

「必ず」を調べるには、**一番早い場合と一番遅い場合**をくらべる。

# ABC228 B - Takahashi's Secret

[問題ページ](https://atcoder.jp/contests/abc228/tasks/abc228_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：知っている人に着くまで進む**

## 問題の要約

N 人の友達がいます。友達 i が秘密を知ると、まだ知らない友達 A_i に教えます。最初に友達 X が知ったとき、最後に何人が知るか求めてください。

- N ≤ 10^5

## 考え方

秘密は X → A_X → … と、1 本の道で伝わります。知った人に印をつけながら進み、もう印のある人に着いたら終わりです。印の数が答えです。

## 小さい例で確認

入力
```text
4 2
3 1 1 2
```

出力
```text
3
```

2 → 1 → 3 → 1（もう知っている）です。

## コード

```python
N, X = map(int, input().split())
A = list(map(int, input().split()))
known = [False] * (N + 1)
now = X
ans = 0
while not known[now]:
    known[now] = True
    ans += 1
    now = A[now - 1]
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 印をつけないと、輪に入ったときに終わりません。

## 覚えておきたいこと

1 本道を進む問題は、**通ったところに印**をつける。

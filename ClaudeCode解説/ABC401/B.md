# ABC401 B - Unauthorized

[問題ページ](https://atcoder.jp/contests/abc401/tasks/abc401_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ログイン中かを持つ**

## 問題の要約

N 回の操作（`login`, `logout`, `public`, `private`）があります。ログインしていないときに `private` をするとエラーです。エラーの回数を求めてください（最初はログインしていない）。

## 考え方

ログイン中かどうかの印を持ち、操作の順に変えていきます。

## 小さい例で確認

入力
```text
6
login
private
public
logout
private
public
```

出力
```text
1
```

5 回目だけエラーです。

## コード

```python
N = int(input())
on = False
ans = 0
for _ in range(N):
    s = input()
    if s == "login":
        on = True
    elif s == "logout":
        on = False
    elif s == "private" and not on:
        ans += 1
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- エラーの後も、操作は続きます。

## 覚えておきたいこと

状態は **True / False の変数**で持つ。

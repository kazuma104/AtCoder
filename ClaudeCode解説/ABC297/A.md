# ABC297 A - Double Click

[問題ページ](https://atcoder.jp/contests/abc297/tasks/abc297_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：となりとの差を見る**

## 問題の要約

時刻 T_1 < T_2 < … にクリックしました。続けて 2 回のクリックの差が D 以下になった、最初の時刻（後の方）を求めてください。なければ −1 です。

## 考え方

となり同士を前から順に調べ、差が D 以下のものが見つかったら、後の時刻を答えて終わります。

## 小さい例で確認

入力
```text
4 500
300 900 1300 1700
```

出力
```text
1300
```

900 と 1300 の差が 400 です。

## コード

```python
N, D = map(int, input().split())
T = list(map(int, input().split()))
ans = -1
for i in range(N - 1):
    if T[i + 1] - T[i] <= D:
        ans = T[i + 1]
        break
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 答えるのは後のクリックの時刻です。

## 覚えておきたいこと

「最初の〜」は、見つけたら `break`。

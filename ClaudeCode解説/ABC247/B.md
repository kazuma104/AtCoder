# ABC247 B - Unique Nicknames

[問題ページ](https://atcoder.jp/contests/abc247/tasks/abc247_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：自分以外に同じ名前がないか**

## 問題の要約

N 人の姓 s_i と名 t_i があります。どの人にも、「自分の姓か名で、ほかのだれの姓とも名とも違う」あだ名をつけられるなら `Yes`、できないなら `No` を出力してください。

- N ≤ 100

## 考え方

人 i について、姓と名それぞれが、ほかの全員の姓や名と同じでないかを調べます。どちらか 1 つでも使えればよいです。N が小さいので、全部くらべます。

## 小さい例で確認

入力
```text
3
tanaka taro
tanaka jiro
suzuki hanako
```

出力
```text
Yes
```

taro, jiro, suzuki などが使えます。

## コード

```python
N = int(input())
P = [input().split() for _ in range(N)]
ok = True
for i in range(N):
    others = {w for j in range(N) if j != i for w in P[j]}
    if P[i][0] in others and P[i][1] in others:
        ok = False
print("Yes" if ok else "No")
```

計算量：O(N²)

## 間違えやすいところ

- 自分の姓と名が同じ文字列の人もいます。自分自身とはくらべません。

## 覚えておきたいこと

「ほかの全員と違う」は、**自分を除いた集合**で調べる。

# ABC301 C - AtCoder Cards

[問題ページ](https://atcoder.jp/contests/abc301/tasks/abc301_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：足りない文字を @ でうめる**

## 問題の要約

同じ長さの文字列 S と T があります。「@」は a, t, c, o, d, e, r のどれかに変えられます。それぞれの文字列の中で自由に並べ替えてよいとき、S と T を同じにできるか判定してください。

- 長さ ≤ 2×10^5

## 考え方

並べ替えられるので、大事なのは**文字ごとの個数**だけです。

文字 c の個数を S と T でくらべ、少ない方は @ を使ってうめなければなりません。

- c が a, t, c, o, d, e, r のどれでもないのに個数が違う → No
- S の方が少ない分の合計が、S の @ の個数をこえる → No
- T も同じ

これらに当てはまらなければ Yes です。長さが同じなので、余った @ の個数も同じになり、同じ文字に変えれば合わせられます。

## 小さい例で確認

入力
```text
ch@ku@ai
choku@@i
```

出力
```text
Yes
```

S では o が、T では a が足りないので、@ でうめます。

## コード

```python
from collections import Counter

S = Counter(input())
T = Counter(input())
need_s = need_t = 0
ok = True
for c in "abcdefghijklmnopqrstuvwxyz":
    if S[c] != T[c] and c not in "atcoder":
        ok = False
    need_s += max(0, T[c] - S[c])
    need_t += max(0, S[c] - T[c])
print("Yes" if ok and need_s <= S["@"] and need_t <= T["@"] else "No")
```

計算量：O(長さ)

## 間違えやすいところ

- 「@」は、どの文字にでも変えられるわけではありません。

## 覚えておきたいこと

並べ替えてよいなら、**文字ごとの個数**だけをくらべる。

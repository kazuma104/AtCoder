# ABC003 B - AtCoderトランプ

[問題ページ](https://atcoder.jp/contests/abc003/tasks/abc003_2) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：場合分け**

## 問題の要約

同じ長さの文字列 S, T があります。`@` は a, t, c, o, d, e, r のどれかに変えられます。S と T を同じにできるなら `You can win`、できないなら `You will lose` と出力してください。

## 考え方

同じ位置の文字同士は、ほかの位置に影響しません。そこで**1文字ずつ**調べます。同じにできるのは次の場合です。

1. もともと同じ文字（両方 `@` の場合も含む）
2. S が `@` で、T が `atcoder` の中の文字
3. T が `@` で、S が `atcoder` の中の文字

1か所でも当てはまらなければ負けです。

## 小さい例で確認

入力
```text
c@t
ca@
```

出力
```text
You can win
```

1文字目は同じ。2文字目は `@` を a に、3文字目は `@` を t にすればそろいます。

## コード

```python
S = input()
T = input()


def can_match(s, t):
    if s == t:
        return True
    if s == "@" and t in "atcoder":
        return True
    if t == "@" and s in "atcoder":
        return True
    return False


if all(can_match(s, t) for s, t in zip(S, T)):
    print("You can win")
else:
    print("You will lose")
```

計算量：O(文字数)

## 間違えやすいところ

- `@` は何にでも変えられるわけではありません。たとえば `@` と `b` はそろえられません。
- `@` は S と T の両方に出てきます。

## 覚えておきたいこと

位置ごとに独立なら、**1文字分の判定を関数にする**と読みやすい。

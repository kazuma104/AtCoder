# ABC049 C - 白昼夢

[問題ページ](https://atcoder.jp/contests/abc049/tasks/arc065_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろから調べる**

## 問題の要約

文字列 S が、`dream`、`dreamer`、`erase`、`eraser` を好きなだけつなげて作れるか判定してください。

- |S| ≤ 10^5

## 考え方

### 前から調べると迷う

`dreamer...` と続くとき、`dreamer` なのか、`dream` + `er...` なのか、前からではすぐに決められません。

### 後ろから調べると迷わない

4つの単語を**逆さま**にすると、次のようになります。

```
maerd, remaerd, esare, resare
```

どれも、ほかの単語の始まりになっていません。だから後ろから見れば、当てはまる単語は必ず1つに決まります。

後ろから順に、当てはまる単語を取り除いていき、全部なくなれば `YES` です。

文字列を実際に切ると遅いので、位置だけを動かします。

## 小さい例で確認

入力
```text
dreamerase
```

出力
```text
YES
```

後ろは `erase` で終わるので取り除くと `dream` です。これも取り除けて、空になります。

## コード

```python
S = input()
words = ("dream", "dreamer", "erase", "eraser")

end = len(S)  # ここより後ろは調べ終わった
while end > 0:
    for word in words:
        if S.endswith(word, 0, end):
            end -= len(word)
            break
    else:  # どれにも当てはまらない
        break
print("YES" if end == 0 else "NO")
```

計算量：O(|S|)

## 間違えやすいところ

- `replace` で単語を順番に消していく方法は、消す順番によって間違えることがあります。

## 覚えておきたいこと

前から決められないときは、**後ろから**見てみる。

# ABC076 C - Dubious Document 2

[問題ページ](https://atcoder.jp/contests/abc076/tasks/abc076_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の位置を試す**

## 問題の要約

一部が `?` になった文字列 S' があります。`?` を文字に変えて、文字列 T を含むようにします。できる文字列のうち、辞書順で最小のものを求めてください。できなければ `UNRESTORABLE` です。

## 考え方

T を置く位置を、全部試します。位置 i に置けるのは、重なるどの文字も「`?` である」か「T の文字と同じ」ときです。

置けたら、残りの `?` は全部 `a` にします。これが、その位置での辞書順最小です。

できた文字列を全部集めて、`min` で辞書順最小を選びます。

## 小さい例で確認

入力
```text
?b??
bc
```

出力
```text
abbc
```

2文字目から置くと `?bc?` → `abca`、3文字目から置くと `?bbc` → `abbc` です。辞書順で小さい `abbc` を選びます。

## コード

```python
S = input()
T = input()

candidates = []
for i in range(len(S) - len(T) + 1):
    if all(s in ("?", t) for s, t in zip(S[i:], T)):
        made = S[:i] + T + S[i + len(T):]
        candidates.append(made.replace("?", "a"))
print(min(candidates) if candidates else "UNRESTORABLE")
```

計算量：O(|S| × |T|)

## 間違えやすいところ

- 「できるだけ右に置く」方法でも解けますが、全部作って `min` を取る方が間違えにくいです。
- T の方が S' より長い場合もあります。そのときは候補が 0 個になります。

## 覚えておきたいこと

文字列が短ければ、**全部作って min** が一番確実。

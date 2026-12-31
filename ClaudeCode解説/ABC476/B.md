# ABC476 B - Wild Card

[問題ページ](https://atcoder.jp/contests/abc476/tasks/abc476_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：* は何にでもなれる**

## 問題の要約

同じ長さの文字列 S と T があります。T の `*` を好きな小文字に変えて S と同じにできるなら `Yes`、できないなら `No` を出力してください。

## 考え方

場所ごとに、T が `*` か、S と T が同じなら合います。全部の場所で合うかを調べます。

## 小さい例で確認

入力
```text
4
abcd
a**d
```

出力
```text
Yes
```

`*` を b と c にします。

## コード

```python
N = int(input())
S = input()
T = input()
print("Yes" if all(t == "*" or s == t for s, t in zip(S, T)) else "No")
```

計算量：O(N)

## 間違えやすいところ

- `*` は 1 つずつ、違う文字にできます。

## 覚えておきたいこと

何でもよい場所があるときは **「* か同じ」**。

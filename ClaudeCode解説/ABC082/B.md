# ABC082 B - Two Anagrams

[問題ページ](https://atcoder.jp/contests/abc082/tasks/abc082_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：片方は最小、もう片方は最大**

## 問題の要約

文字列 s と t の文字を、それぞれ好きな順に並べ替えて、辞書順で `s' < t'` にできるなら `Yes`、できないなら `No` を出力してください。

## 考え方

s' はなるべく小さく、t' はなるべく大きくします。

- s は、文字を小さい順に並べると最小
- t は、文字を大きい順に並べると最大

それでも `s' < t'` にならなければ、どう並べても無理です。

## 小さい例で確認

入力
```text
yx
axy
```

出力
```text
Yes
```

xy と yxa をくらべます。

## コード

```python
s = sorted(input())
t = sorted(input(), reverse=True)
print("Yes" if s < t else "No")
```

計算量：O(n log n)

## 間違えやすいところ

- 等しいときは `No` です。

## 覚えておきたいこと

「できるか」は、**一番有利な場合だけ**を調べる。

# ABC394 B - cat

[問題ページ](https://atcoder.jp/contests/abc394/tasks/abc394_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さの順に並べる**

## 問題の要約

長さの違う N 個の文字列を、短い順に並べて、つなげて出力してください。

## 考え方

`sorted` に `key=len` を渡すと、長さの順に並びます。

## 小さい例で確認

入力
```text
3
tc
oder
a
```

出力
```text
atcoder
```

a, tc, oder の順です。

## コード

```python
N = int(input())
print("".join(sorted([input() for _ in range(N)], key=len)))
```

計算量：O(N log N)

## 間違えやすいところ

- `key` がないと、辞書順になります。

## 覚えておきたいこと

並べる基準は `key=` で決める。

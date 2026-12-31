# ABC264 A - "atcoder".substr()

[問題ページ](https://atcoder.jp/contests/abc264/tasks/abc264_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分文字列**

## 問題の要約

文字列 `atcoder` の、L 文字目から R 文字目までを出力してください。

## 考え方

`S[L-1:R]` です。

## 小さい例で確認

入力
```text
3 6
```

出力
```text
code
```

3〜6 文字目です。

## コード

```python
L, R = map(int, input().split())
print("atcoder"[L - 1:R])
```

計算量：O(1)

## 間違えやすいところ

- 終わりは R のままです（`[a:b]` は b を含まない）。

## 覚えておきたいこと

L〜R 文字目は `[L - 1:R]`。

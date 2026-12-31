# ABC284 A - Sequence of Strings

[問題ページ](https://atcoder.jp/contests/abc284/tasks/abc284_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆の順に出力**

## 問題の要約

N 個の文字列を、逆の順に 1 行ずつ出力してください。

## 考え方

リストに入れて、`[::-1]` で逆にします。

## 小さい例で確認

入力
```text
3
Takahashi
Aoki
Snuke
```

出力
```text
Snuke
Aoki
Takahashi
```

最後から出力します。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
for s in S[::-1]:
    print(s)
```

計算量：O(N)

## 間違えやすいところ

- 文字列自体を逆にするのではありません。

## 覚えておきたいこと

逆の順は `[::-1]`。

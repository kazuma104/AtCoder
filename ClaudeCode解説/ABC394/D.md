# ABC394 D - Colorful Bracket Sequence

[問題ページ](https://atcoder.jp/contests/abc394/tasks/abc394_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：スタックで、最後に開いたかっことくらべる**

## 問題の要約

`( ) [ ] < >` からなる文字列が、`()`, `[]`, `<>` を消すことをくり返して、空にできるかどうかを答えてください。

- |S| ≤ 2×10^5

## 考え方

かっこの対応は、**スタック**（後に入れたものを先に出す）で調べます。

- 開くかっこなら、スタックに積む
- 閉じるかっこなら、スタックの一番上が、同じ種類の開くかっこでなければならない。合っていれば取り出し、違えば `No`

最後にスタックが空なら `Yes` です。

## 小さい例で確認

入力
```text
([])<>()
```

出力
```text
Yes
```

[] を消すと ()<>() になります。

## コード

```python
S = input()
pair = {")": "(", "]": "[", ">": "<"}
stack = []
ok = True
for c in S:
    if c in pair:
        if not stack or stack.pop() != pair[c]:
            ok = False
            break
    else:
        stack.append(c)
print("Yes" if ok and not stack else "No")
```

計算量：O(|S|)

## 間違えやすいところ

- `([)]` は、個数が合っていても `No` です。
- 最後に、開いたままのかっこが残っていないかも調べます。

## 覚えておきたいこと

かっこの対応は**スタック**。

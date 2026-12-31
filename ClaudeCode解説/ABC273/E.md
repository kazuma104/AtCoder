# ABC273 E - Notebook

[問題ページ](https://atcoder.jp/contests/abc273/tasks/abc273_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数列を木の頂点で表す**

## 問題の要約

数列 A に対して、「x を後ろに追加」「最後を削除」「ノートの y ページに A を保存」「z ページの数列を A にする」を Q 回行い、毎回の後の A の最後の数を答えてください。

- Q ≤ 5×10^5

## 考え方

保存や読み出しのたびに数列を全部コピーすると、遅すぎます。

数列を、**木の頂点**で表します。

- 根は空の数列
- 頂点 v の子は、v の数列の後ろに数を1つ追加したもの

すると、数列は「頂点の番号」1つだけで表せます。

- 追加：今の頂点の下に、新しい頂点を作って移る
- 削除：親に移る（根のときは動かない）
- 保存：ノートの辞書に、今の頂点の番号を書く
- 読み出し：書いてある番号に移る

どの操作も O(1) です。古い数列は木に残っているので、いつでももどれます。

## 小さい例で確認

入力
```text
6
ADD 5
SAVE 1
ADD 7
DELETE
DELETE
LOAD 1
```

出力
```text
5 5 7 5 -1 5
```

ページ1には [5] が保存されています。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    Q = int(data[0])
    parent = [0]
    value = [-1]  # 頂点が表す数列の、最後の数
    note = {}
    now = 0
    out = []
    pos = 1
    for _ in range(Q):
        command = data[pos]
        if command == "DELETE":
            now = parent[now]
            pos += 1
        else:
            x = data[pos + 1]
            pos += 2
            if command == "ADD":
                parent.append(now)
                value.append(x)
                now = len(value) - 1
            elif command == "SAVE":
                note[x] = now
            else:
                now = note.get(x, 0)
        out.append(value[now])
    print(*out)


main()
```

計算量：O(Q)

## 間違えやすいところ

- 何も書かれていないページを読むと、空の数列になります。

## 覚えておきたいこと

「昔の状態にもどる」操作は、**状態を木の頂点で表して、番号だけを覚える**。

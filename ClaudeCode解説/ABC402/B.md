# ABC402 B - Restaurant Queue

[問題ページ](https://atcoder.jp/contests/abc402/tasks/abc402_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：キュー**

## 問題の要約

待ち行列に、Q 個の命令を行います。`1 X` は番号 X の人が最後に並ぶ、`2` は先頭の人を案内して、その番号を出力する、です。

## 考え方

先に入れたものを先に出すのは、**キュー**です。Python では `deque` を使うと、先頭から速く取り出せます。

## 小さい例で確認

入力
```text
6
1 3
1 1
1 15
2
1 3
2
```

出力
```text
3
1
```

並んだ順に出ます。

## コード

```python
from collections import deque

q = deque()
for _ in range(int(input())):
    s = input().split()
    if s[0] == "1":
        q.append(s[1])
    else:
        print(q.popleft())
```

計算量：O(Q)

## 間違えやすいところ

- リストの `pop(0)` でも動きますが、長いときは遅くなります。

## 覚えておきたいこと

並んだ順に出すのは `deque` の `append` と `popleft`。

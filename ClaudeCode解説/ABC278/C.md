# ABC278 C - FF

[問題ページ](https://atcoder.jp/contests/abc278/tasks/abc278_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：組をまとめて集合に入れる**

## 問題の要約

SNS のフォローについて、「A が B をフォロー」「A が B のフォローを解除」「A と B がおたがいにフォローしているかを答える」を順に行ってください。

- N ≤ 10^9、Q ≤ 2×10^5

## 考え方

「A が B をフォローしている」ことを、組 `(A, B)` として**集合（set）**に入れます。

- フォロー：`(A, B)` を追加
- 解除：`(A, B)` を取り除く
- 確認：`(A, B)` と `(B, A)` の両方があるか

set への追加・削除・確認は、どれも O(1) です。ユーザーが 10^9 人いても、覚えるのは多くても Q 組だけです。

## 小さい例で確認

入力
```text
3 4
1 1 2
3 1 2
1 2 1
3 1 2
```

出力
```text
No
Yes
```

2回目の確認では、おたがいにフォローしています。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
follow = set()
for _ in range(Q):
    t, a, b = map(int, input().split())
    if t == 1:
        follow.add((a, b))
    elif t == 2:
        follow.discard((a, b))
    else:
        print("Yes" if (a, b) in follow and (b, a) in follow else "No")
```

計算量：O(Q)

## 間違えやすいところ

- ないものを `remove` で消すとエラーになります。`discard` を使います。

## 覚えておきたいこと

「関係があるか」は、**組を集合に入れて**調べる。

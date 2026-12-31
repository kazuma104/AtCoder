# ABC251 C - Poem Online Judge

[問題ページ](https://atcoder.jp/contests/abc251/tasks/abc251_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：初めて出た文字列だけを見る**

## 問題の要約

N 回の提出（文字列 S_i と得点 T_i）があります。同じ文字列が前に出ていないもの（オリジナル）の中で、得点が一番高く、同じなら一番早いものは何番目ですか。

- N ≤ 10^5

## 考え方

今までに出た文字列を**集合**に入れておきます。前から順に見て、

- 集合に入っていれば、無視する
- 入っていなければオリジナル。集合に入れ、得点が今の最高より**高い**ときだけ更新する

「同じなら早い方」なので、同点では更新しません。

## 小さい例で確認

入力
```text
3
aaa 10
bbb 20
aaa 30
```

出力
```text
2
```

3番目の aaa はオリジナルではありません。

## コード

```python
import sys
input = sys.stdin.readline

seen = set()
best = -1
answer = 0
for i in range(1, int(input()) + 1):
    s, t = input().split()
    if s in seen:
        continue
    seen.add(s)
    if int(t) > best:
        best = int(t)
        answer = i
print(answer)
```

計算量：O(N)

## 間違えやすいところ

- 得点は 0 のこともあるので、最初の最高点は −1 にします。

## 覚えておきたいこと

「初めて出たか」は**集合**で調べる。同点の扱いは `>` と `>=` の違い。

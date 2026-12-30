# ABC443 C - Chokutter Addiction

[問題ページ](https://atcoder.jp/contests/abc443/tasks/abc443_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：開いている時間を順に足す**

## 問題の要約

高橋くんは、時刻 0 に SNS を開きます。青木くんが通ると（時刻 A_i）、開いていれば閉じ、100 秒後にまた開きます。時刻 T までに、合計何秒見ていましたか。

- N ≤ 3×10^5

## 考え方

「最後に開いた時刻」 `opened` を持ちます。最初は 0 です。

時刻 A_i に青木くんが通ったとき、

- `opened` 以後なら（開いている）：`A_i − opened` 秒見ていた。次に開くのは `A_i + 100`
- `opened` より前なら（まだ閉じている）：何も起こらない

最後に、T まで開いていた分 `T − opened` を足します（マイナスなら 0）。

## 小さい例で確認

入力
```text
3 500
100 150 400
```

出力
```text
300
```

0〜100、200〜400 の 300 秒です。

## コード

```python
N, T = map(int, input().split())
A = list(map(int, input().split())) if N > 0 else []
opened = 0
ans = 0
for a in A:
    if a >= opened:
        ans += a - opened
        opened = a + 100
print(ans + max(0, T - opened))
```

計算量：O(N)

## 間違えやすいところ

- 閉じている間に通られても、開く時刻はのびません。

## 覚えておきたいこと

時間の問題は、**次に状態が変わる時刻**を1つ持って、順に見る。

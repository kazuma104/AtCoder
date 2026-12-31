# ABC356 C - Keys

[問題ページ](https://atcoder.jp/contests/abc356/tasks/abc356_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：正しい鍵の組み合わせを全部試す**

## 問題の要約

N 本の鍵のうち何本かが正しい鍵です。正しい鍵を K 本以上さすとドアが開きます。M 回のテストの結果（さした鍵と、開いたか）に矛盾しない組み合わせは何通りですか。

- N ≤ 15、M ≤ 100

## 考え方

「どの鍵が正しいか」は `2^15` = 32768 通りなので、**全部試せます**。

組み合わせと、テストでさした鍵を、どちらも**ビット**で表します。すると、さした中の正しい鍵の本数は、2つの AND の 1 の個数です。

全部のテストについて、「K 本以上か」と「開いたか」が一致していれば、数えます。

## 小さい例で確認

入力
```text
3 2 2
3 1 2 3 o
2 2 3 x
```

出力
```text
2
```

{1, 2} と {1, 3} です。

## コード

```python
N, M, K = map(int, input().split())
tests = []
for _ in range(M):
    _, *keys, result = input().split()
    mask = sum(1 << int(a) - 1 for a in keys)
    tests.append((mask, result == "o"))
ans = 0
for S in range(1 << N):
    if all((bin(S & mask).count("1") >= K) == opened for mask, opened in tests):
        ans += 1
print(ans)
```

計算量：O(2^N × M)

## 間違えやすいところ

- どの組み合わせも矛盾するなら、答えは 0 です。

## 覚えておきたいこと

N が 15 くらいなら、**選び方を全部、ビットで試す**。

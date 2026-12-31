# ABC293 B - Call the ID Number

[問題ページ](https://atcoder.jp/contests/abc293/tasks/abc293_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：呼ばれた印をつける**

## 問題の要約

人 1 から人 N が順に、自分がまだ呼ばれていなければ、人 A_i を呼びます。最後まで呼ばれなかった人の人数と、番号を小さい順に出力してください。

- N ≤ 2 × 10^5

## 考え方

呼ばれたかどうかの印を持ち、書かれた通りに順に行います。

## 小さい例で確認

入力
```text
5
3 1 4 5 4
```

出力
```text
2
2 4
```

1 が 3 を、2 が 1 を、4 が 5 を呼びます。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
called = [False] * N
for i in range(N):
    if not called[i]:
        called[A[i] - 1] = True
ans = [i + 1 for i in range(N) if not called[i]]
print(len(ans))
print(*ans)
```

計算量：O(N)

## 間違えやすいところ

- 呼ばれた人は、もうだれも呼びません。

## 覚えておきたいこと

状態は**印のリスト**で持つ。

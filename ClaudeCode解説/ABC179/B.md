# ABC179 B - Go to Jail

[問題ページ](https://atcoder.jp/contests/abc179/tasks/abc179_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：続いた回数を数える**

## 問題の要約

サイコロ 2 個を N 回振りました。2 つが同じ目（ゾロ目）が 3 回以上続いたなら `Yes`、なければ `No` を出力してください。

## 考え方

今、ゾロ目が続いている回数を持ちます。ゾロ目なら 1 増やし、違えば 0 にもどします。一度でも 3 になれば `Yes` です。

## 小さい例で確認

入力
```text
5
1 2
6 6
4 4
3 3
3 2
```

出力
```text
Yes
```

2〜4 回目がゾロ目です。

## コード

```python
N = int(input())
run = 0
ok = False
for _ in range(N):
    a, b = input().split()
    run = run + 1 if a == b else 0
    if run >= 3:
        ok = True
print("Yes" if ok else "No")
```

計算量：O(N)

## 間違えやすいところ

- 合計で 3 回ではなく、続けて 3 回です。

## 覚えておきたいこと

続いた回数は、**増やすか 0 にもどす**。

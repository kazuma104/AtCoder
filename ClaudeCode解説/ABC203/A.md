# ABC203 A - Chinchirorin

[問題ページ](https://atcoder.jp/contests/abc203/tasks/abc203_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ2つを探す**

## 問題の要約

3 つのサイコロの目のうち、2 つが同じなら残りの 1 つの目を、同じものがなければ 0 を出力してください。

## 考え方

3 通りの組をくらべます。3 つとも同じときは、どれを出力しても同じ値です。

## 小さい例で確認

入力
```text
2 5 2
```

出力
```text
5
```

2 が 2 つあります。

## コード

```python
a, b, c = map(int, input().split())
if a == b:
    print(c)
elif a == c:
    print(b)
elif b == c:
    print(a)
else:
    print(0)
```

計算量：O(1)

## 間違えやすいところ

- 出力するのは、同じ 2 つの目ではなく、残りの目です。

## 覚えておきたいこと

3 つの中の組は **3 通り**。

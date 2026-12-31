# ABC243 B - Hit and Blow

[問題ページ](https://atcoder.jp/contests/abc243/tasks/abc243_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ場所と、違う場所**

## 問題の要約

長さ N の列 A, B（それぞれ中身は全部違う）があります。「同じ場所で一致する数の個数」と「両方にあるが場所が違う数の個数」を出力してください。

- N ≤ 1000

## 考え方

1 つ目は `zip` で数えます。

両方に含まれる数の個数は、集合の共通部分の大きさです。そこから 1 つ目を引けば、2 つ目が求まります。

## 小さい例で確認

入力
```text
4
1 3 5 2
2 3 1 4
```

出力
```text
1
2
```

3 が同じ場所、1 と 2 が違う場所です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
same = sum(a == b for a, b in zip(A, B))
print(same)
print(len(set(A) & set(B)) - same)
```

計算量：O(N)

## 間違えやすいところ

- 2 つ目に、場所が同じものを入れないようにします。

## 覚えておきたいこと

「場所が違うもの」は、**全体から同じ場所のものを引く**。
